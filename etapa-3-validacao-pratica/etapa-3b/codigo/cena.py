#!/usr/bin/env python3
"""Cena da Etapa 3 (vertical slice): timeline deterministica render(t).

Principios herdados do Experimento 2:
- shaping do run completo 1x por run via hb_shape_seguro (unica porta);
- animacao desloca/esmaece bitmaps por glyph ID agrupados por palavra/cluster,
  NUNCA re-shapeia substring;
- fonte variavel: mesmas coords em HarfBuzz e FreeType (helper glyphid_var);
  layout fixo declarado = origens dos glifos congeladas no shaping de referencia,
  so a rasterizacao muda com o eixo (sem reflow).
Midia do arco e do preenchimento do heroi: SINTETICA, gerada por codigo
(declarado; nao e foto/video real).
"""
import hashlib, json, math, os, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
HELPER = ROOT / "codigo" / "glyphid_var"
W, H, FPS, DUR = 1080, 1920, 30, 10.0

# ---------------------------------------------------------------- fontes (assets externos)
# Etapa 3B: nenhum caminho absoluto. A raiz das fontes vem de
# config/fontes.json: variavel de ambiente (padrao MOTOR_FONTES_RAIZ) ou,
# sem ela, raiz_padrao_relativa resolvida a partir de ROOT (clone limpo:
# fontes/ ao lado de codigo/ e config/). Caminhos relativos na variavel de
# ambiente sao resolvidos a partir do diretorio de trabalho atual.
class FonteError(RuntimeError):
    pass

def _carregar_config_fontes():
    cfg_path = ROOT / "config" / "fontes.json"
    if not cfg_path.is_file():
        raise FonteError(f"config de fontes ausente: {cfg_path}")
    cfg = json.loads(cfg_path.read_text())
    var = cfg.get("variavel_ambiente_raiz", "MOTOR_FONTES_RAIZ")
    raiz_env = os.environ.get(var, "").strip()
    if raiz_env:
        raiz = Path(raiz_env).expanduser()
        if not raiz.is_absolute():
            raiz = Path.cwd() / raiz
        origem_raiz = f"variavel de ambiente {var}"
    else:
        raiz = ROOT / cfg.get("raiz_padrao_relativa", "fontes")
        origem_raiz = "raiz_padrao_relativa de config/fontes.json"
    return cfg, var, raiz.resolve(), origem_raiz

_CFG_FONTES, _VAR_RAIZ_FONTES, RAIZ_FONTES, _ORIGEM_RAIZ_FONTES = _carregar_config_fontes()
FONTES_META = _CFG_FONTES["fontes"]
FONTES = {nome: str(RAIZ_FONTES / meta["arquivo_relativo"])
          for nome, meta in FONTES_META.items()}

_fontes_verificadas = None
def verificar_fontes():
    """Gate pre-render: existencia + tamanho + SHA-256 de cada fonte.

    Falha explicita (FonteError) antes de qualquer shaping/render se uma
    fonte estiver ausente ou com bytes divergentes dos declarados em
    config/fontes.json. Resultado positivo e cacheado no processo."""
    global _fontes_verificadas
    if _fontes_verificadas is not None:
        return _fontes_verificadas
    info = {}
    for nome, meta in FONTES_META.items():
        caminho = Path(FONTES[nome])
        if not caminho.is_file():
            raise FonteError(
                f"fonte ausente: {nome} esperado em {caminho} "
                f"(raiz {RAIZ_FONTES}, via {_ORIGEM_RAIZ_FONTES}). "
                f"Coloque as fontes sob a raiz mantendo as subpastas de "
                f"config/fontes.json ou aponte {_VAR_RAIZ_FONTES} para a "
                f"raiz existente. Ver README.md (assets externos).")
        dados = caminho.read_bytes()
        sha = hashlib.sha256(dados).hexdigest()
        if len(dados) != meta["bytes"] or sha != meta["sha256"]:
            raise FonteError(
                f"fonte divergente: {nome} em {caminho}: "
                f"tamanho {len(dados)} bytes (esperado {meta['bytes']}), "
                f"sha256 {sha} (esperado {meta['sha256']}). "
                f"Reproducao exata exige os bytes declarados em "
                f"config/fontes.json; nao renderizando com fonte diferente.")
        info[nome] = {"caminho": str(caminho), "bytes": len(dados), "sha256": sha}
    _fontes_verificadas = info
    return info

# ---------------------------------------------------------------- shaping seguro
class ShapingError(RuntimeError):
    pass

_stats = {"chamadas_shaping": 0, "chamadas_bitmaps": 0, "bitmaps_pedidos": 0}

def _helper(modo, linhas):
    r = subprocess.run([str(HELPER), modo], input="\n".join(linhas) + "\n",
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise ShapingError(f"helper {modo} exit={r.returncode}: {r.stderr.strip()}")
    return [json.loads(l) for l in r.stdout.splitlines() if l.strip()]

def hb_shape_seguro(run_id, fonte, size_px, coords, texto, features="-"):
    """Unica porta de shaping: run completo, validacoes explicitas, sem substring."""
    if not texto:
        raise ShapingError("texto vazio")
    _stats["chamadas_shaping"] += 1
    linha = "\t".join([run_id, FONTES[fonte], str(size_px), features, "0", coords, texto])
    (d,) = _helper("shape", [linha])
    if "error" in d:
        raise ShapingError(f"shaping {run_id}: {d['error']}")
    glyphs = d["glyphs"]
    if any(g["glyph_id"] == 0 for g in glyphs):
        raise ShapingError(f"shaping {run_id}: glyph .notdef presente (cobertura falhou)")
    clusters = [g["cluster_byte"] for g in glyphs]
    if clusters != sorted(clusters):
        raise ShapingError(f"shaping {run_id}: clusters nao monotonicos (LTR esperado)")
    d["texto"] = texto; d["fonte"] = fonte; d["coords_ref"] = coords
    return d

# ---------------------------------------------------------------- cache de bitmaps
_cache = {}

def bitmaps(pedidos):
    """pedidos: lista de chaves (fonte,size,gid,frac_x,frac_y,coords).
    Devolve dict chave -> (bitmap uint8 2D, left, top). Batch num processo so."""
    faltam = [k for k in dict.fromkeys(pedidos) if k not in _cache]
    if faltam:
        linhas = []
        for i, (fonte, size, gid, fx, fy, coords) in enumerate(faltam):
            linhas.append("\t".join([str(i), FONTES[fonte], str(size), str(gid),
                                     str(fx), str(fy), "nohint", coords, "-"]))
        _stats["chamadas_bitmaps"] += 1
        _stats["bitmaps_pedidos"] += len(faltam)
        for k, d in zip(faltam, _helper("bitmaps", linhas)):
            if "error" in d:
                raise ShapingError(f"bitmap {k}: {d['error']}")
            w, h = d["bitmap_w"], d["bitmap_h"]
            bmp = np.frombuffer(bytes.fromhex(d["bitmap_hex"]), dtype=np.uint8).reshape(h, w).copy() \
                if w and h else np.zeros((0, 0), np.uint8)
            _cache[k] = (bmp, d["bitmap_left"], d["bitmap_top"])
    return {k: _cache[k] for k in pedidos}

# ---------------------------------------------------------------- runs da cena
def _palavras(texto):
    """Intervalos de bytes UTF-8 de cada palavra (para agrupar glifos)."""
    out, pos = [], 0
    for parte in texto.split(" "):
        b = len(parte.encode())
        out.append((pos, pos + b)); pos += b + 1
    return out

class Run:
    def __init__(self, run_id, fonte, size, coords_ref, texto, baseline,
                 tracking=0.0, x_centro=W / 2):
        d = hb_shape_seguro(run_id, fonte, size, coords_ref, texto)
        self.id, self.fonte, self.size, self.texto = run_id, fonte, size, texto
        self.coords_ref, self.baseline, self.tracking = coords_ref, baseline, tracking
        self.shaping = d
        total = d["total_x_advance_64"] / 64.0 + tracking * max(0, len(d["glyphs"]) - 1)
        self.total_px = total
        x0 = x_centro - total / 2.0
        palavras = _palavras(texto)
        clusters = sorted({g["cluster_byte"] for g in d["glyphs"]})
        self.glyphs = []
        for i, g in enumerate(d["glyphs"]):
            ox = x0 + g["abs_x_64"] / 64.0 + tracking * i
            oy = baseline - g["abs_y_64"] / 64.0
            palavra = next((j for j, (a, b) in enumerate(palavras)
                            if a <= g["cluster_byte"] < b), len(palavras) - 1)
            self.glyphs.append({**g, "origem_x": ox, "origem_y": oy,
                                "palavra": palavra,
                                "cluster_idx": clusters.index(g["cluster_byte"])})
        self.n_palavras = len(palavras)
        self.n_clusters = len(clusters)

RUNS = {}
def construir_runs():
    if RUNS:
        return RUNS
    verificar_fontes()  # gate: nenhum shaping com fonte ausente/divergente
    RUNS["eyebrow"] = Run("eyebrow", "montserrat", 44, "wght=700",
                          "MANHÃ DE AÇÚCAR", baseline=212, tracking=12.0)
    RUNS["heroi"] = Run("heroi", "fraunces", 258, "wght=650,opsz=144,SOFT=50,WONK=1",
                        "coração", baseline=1288)
    RUNS["frase1"] = Run("frase1", "montserrat", 64, "wght=600",
                         "meu coração, não esquece", baseline=1452)
    RUNS["frase2"] = Run("frase2", "montserrat", 64, "wght=600",
                         "a manhã de açúcar e café!", baseline=1556)
    RUNS["assinatura"] = Run("assinatura", "caveat", 124, "wght=600",
                             "não esquece!", baseline=1748)
    RUNS["rodape"] = Run("rodape", "montserrat", 30, "wght=500",
                         "áudio e imagem sintéticos · prova técnica", baseline=1872)
    return RUNS

# ---------------------------------------------------------------- utilidades
def clamp01(x):
    return 0.0 if x < 0 else 1.0 if x > 1 else x

def ease_out(p):
    return 1.0 - (1.0 - p) ** 3

def smooth(p):
    p = clamp01(p); return p * p * (3 - 2 * p)

def lerp(a, b, p):
    return a + (b - a) * p

def cor(hexs):
    return np.array([int(hexs[i:i+2], 16) / 255.0 for i in (1, 3, 5)], np.float32)

def coords_com_wght(coords_ref, wght):
    partes = [p for p in coords_ref.split(",") if not p.startswith("wght=")]
    return ",".join([f"wght={int(round(wght / 10.0)) * 10}"] + partes)

def wght_animado(t, t_ini, t_pico, wght_ini, wght_pico, wght_ref, t_repouso=8.8):
    """Sobe ao pico e retorna EXATAMENTE ao valor de referencia no repouso."""
    if t < t_ini:
        return wght_ini
    if t < t_pico:
        return lerp(wght_ini, wght_pico, smooth((t - t_ini) / (t_pico - t_ini)))
    if t < t_repouso:
        return lerp(wght_pico, wght_ref, smooth((t - t_pico) / (t_repouso - t_pico)))
    return wght_ref

# ---------------------------------------------------------------- camadas estaticas
def _gradiente(topo, base):
    g = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    return (cor(topo)[None, None, :] * (1 - g) + cor(base)[None, None, :] * g) \
        .repeat(W, axis=1).copy()

_BG_A = _gradiente("#f7ecd4", "#eed9b4")
_BG_B = _gradiente("#0c2833", "#17424a")
_rng = np.random.default_rng(20261213)
_GRAO = _rng.random((H, W), dtype=np.float32)
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
_VINHETA = np.clip((( _xx - W/2) / (W * 0.72)) ** 2 + ((_yy - H/2) / (H * 0.62)) ** 2, 0, 1)

# arco: geometria declarada
ARCO = {"cx": 540.0, "r": 350.0, "cy_topo": 632.0, "base": 988.0, "canto": 36.0}
def mascara_arco(revela=1.0):
    """Mascara float 0..1 do arco (crop), com antialias por distancia aproximada.
    revela<1: o arco cresce a partir da base (transicao de entrada)."""
    x0, x1 = int(ARCO["cx"] - ARCO["r"] - 64), int(ARCO["cx"] + ARCO["r"] + 64)
    y0, y1 = int(ARCO["cy_topo"] - ARCO["r"] - 64), int(ARCO["base"] + 64)
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    r = ARCO["r"] * (0.55 + 0.45 * revela)
    base = ARCO["base"]
    cy = base - (base - ARCO["cy_topo"]) * revela
    # SDF: uniao disco (topo) + retangulo [cy, base] (box SDF correto, sem costura)
    d_circ = np.hypot(xx - ARCO["cx"], yy - cy) - r
    qx = np.abs(xx - ARCO["cx"]) - r
    qy = np.abs(yy - (cy + base) / 2.0) - (base - cy) / 2.0
    d_ret = np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0)
    d = np.maximum(np.minimum(d_circ, d_ret), yy - base)  # base reta sempre
    # cantos inferiores arredondados (aprox. por corte diagonal suave)
    m = np.clip(0.5 - d, 0, 1)
    return m, (x0, y0, x1, y1)

def textura_sintetica(t, w, h, noite, fase=0.0, sol_x=0.5):
    """'Por do sol / noite sobre o mar' — video sintetico gerado por codigo.
    Deterministico em t. Devolve float32 hxwx3 em 0..1."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    u, v = xx / max(w - 1, 1), yy / max(h - 1, 1)
    # ceu: gradiente dia -> noite
    ceu_dia = (cor("#f9d976")[None, None, :] * (1 - v[..., None]) +
               cor("#e2703a")[None, None, :] * v[..., None])
    ceu_noite = (cor("#0b2530")[None, None, :] * (1 - v[..., None]) +
                 cor("#1d4e5a")[None, None, :] * v[..., None])
    img = ceu_dia * (1 - noite) + ceu_noite * noite
    # sol (dia) que desce / lua (noite) que sobe
    sol_y = lerp(0.62, 0.78, clamp01(t / 10.0))
    lua_y = lerp(0.30, 0.24, clamp01(t / 10.0))
    d_sol = np.hypot(u - sol_x, (v - sol_y) * h / w)
    sol = np.clip((0.20 - d_sol) * 40, 0, 1)[..., None]
    img = img * (1 - sol * (1 - noite)) + cor("#fff3c4")[None, None, :] * sol * (1 - noite)
    d_lua = np.hypot(u - 0.68, (v - lua_y) * h / w)
    lua = np.clip((0.085 - d_lua) * 60, 0, 1)[..., None]
    img = img * (1 - lua * noite) + cor("#f6ead2")[None, None, :] * lua * noite
    # mar na metade inferior: faixas onduladas + brilho
    mar = smooth((v - 0.58) / 0.06)[..., None] if False else \
        np.clip((v - 0.58) / 0.06, 0, 1)[..., None]
    ondas = 0.5 + 0.5 * np.sin((v * 46.0) + 2.2 * np.sin(u * 9.0 + t * 1.7 + fase)
                               - t * 2.6 + fase)
    brilho = np.exp(-((u - sol_x) ** 2) / 0.012) * (0.35 + 0.65 * ondas)
    mar_dia = cor("#1d6f77")[None, None, :] * (0.75 + 0.45 * ondas[..., None]) \
        + cor("#f9d976")[None, None, :] * (brilho * 0.55)[..., None]
    mar_noite = cor("#0f3a44")[None, None, :] * (0.8 + 0.4 * ondas[..., None]) \
        + cor("#f6ead2")[None, None, :] * (brilho * 0.30)[..., None]
    mar_cor = mar_dia * (1 - noite) + mar_noite * noite
    img = img * (1 - mar) + mar_cor * mar
    # estrelas deterministicas (noite)
    if noite > 0.01:
        rng = np.random.default_rng(777)
        sx = rng.integers(0, w, 140); sy = rng.integers(0, int(h * 0.55), 140)
        img[sy, sx] = img[sy, sx] * (1 - noite) + noite * 0.95
    return np.clip(img, 0, 1).astype(np.float32)

def deslocar_x(img, amp, freq, t, vel):
    """Displacement horizontal ondulado (controle independente)."""
    if amp <= 0.01:
        return img
    h, w = img.shape[:2]
    yy = np.arange(h, dtype=np.float32)
    shift = np.round(amp * np.sin(yy * freq * 6.28318 + t * vel)).astype(int)
    xx = (np.arange(w)[None, :] - shift[:, None]) % w
    return img[np.arange(h)[:, None], xx]

def compor_sobre(base, camada_rgb, alfa):
    a = alfa[..., None]
    return base * (1 - a) + camada_rgb * a

def sombra_de(mascara, cfg, pad=64):
    """Sombra+blur a partir de uma mascara float (crop), com padding p/ o blur
    nao cortar na borda do crop (sem halo retangular). Devolve (sombra, pad)."""
    m = np.pad(np.clip(mascara, 0, 1), pad)
    img = Image.fromarray((m * 255).astype(np.uint8))
    img = img.filter(ImageFilter.GaussianBlur(cfg["blur_px"]))
    return np.asarray(img, np.float32) / 255.0 * cfg["opacidade"], pad

def aplicar_sombra(img, masc, caixa, cfg, cor_sombra, escala=1.0):
    sh, pad = sombra_de(masc, cfg)
    x0, y0, x1, y1 = caixa
    dx, dy = cfg["dx"], cfg["dy"]
    sx0, sy0 = max(0, x0 - pad + dx), max(0, y0 - pad + dy)
    sx1, sy1 = min(W, x1 + pad + dx), min(H, y1 + pad + dy)
    sub = sh[sy0 - (y0 - pad + dy):sy1 - (y0 - pad + dy),
             sx0 - (x0 - pad + dx):sx1 - (x0 - pad + dx)] * escala
    img[sy0:sy1, sx0:sx1] = compor_sobre(
        img[sy0:sy1, sx0:sx1], np.broadcast_to(cor_sombra, (sy1 - sy0, sx1 - sx0, 3)), sub)
    return img

# ---------------------------------------------------------------- texto
def mascara_run(run, t, evento_t, granularidade, stagger, dur, rise,
                coords, forcar_repouso=False, palavra_offset=0):
    """Mascara alfa (crop) do run animado por palavra ou cluster.
    Origens fixas do shaping de referencia; dy inteiro, alfa por grupo."""
    pedidos, itens = [], []
    for g in run.glyphs:
        idx = g["palavra"] + palavra_offset if granularidade == "palavra" else g["cluster_idx"]
        if forcar_repouso:
            p = 1.0
        else:
            p = ease_out(clamp01((t - (evento_t + idx * stagger)) / dur))
        if p <= 0:
            continue
        dy = int(round((1 - p) * rise))
        ox, oy = g["origem_x"], g["origem_y"] + dy
        ix, iy = math.floor(ox), math.floor(oy)
        fx = int(round((ox - ix) * 64)); fy = -int(round((oy - iy) * 64))
        chave = (run.fonte, run.size, g["glyph_id"], fx % 64, fy, coords)
        if fx == 64:
            ix += 1; chave = (run.fonte, run.size, g["glyph_id"], 0, fy, coords)
        pedidos.append(chave); itens.append((chave, ix, iy, p))
    if not itens:
        return None, None
    bmps = bitmaps(pedidos)
    x0 = min(ix + bmps[k][1] for k, ix, iy, p in itens) - 4
    y0 = min(iy - bmps[k][2] for k, ix, iy, p in itens) - 4
    x1 = max(ix + bmps[k][1] + bmps[k][0].shape[1] for k, ix, iy, p in itens) + 4
    y1 = max(iy - bmps[k][2] + bmps[k][0].shape[0] for k, ix, iy, p in itens) + 4
    x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(W, x1), min(H, y1)
    cov = np.zeros((y1 - y0, x1 - x0), np.float32)
    for k, ix, iy, p in itens:
        bmp, left, top = bmps[k]
        if bmp.size == 0:
            continue
        gx, gy = ix + left - x0, iy - top - y0
        # recorte seguro nas bordas do crop
        sx0, sy0 = max(0, -gx), max(0, -gy)
        sx1 = min(bmp.shape[1], cov.shape[1] - gx); sy1 = min(bmp.shape[0], cov.shape[0] - gy)
        if sx1 <= sx0 or sy1 <= sy0:
            continue
        a = bmp[sy0:sy1, sx0:sx1].astype(np.float32) / 255.0 * p
        dst = cov[gy + sy0:gy + sy1, gx + sx0:gx + sx1]
        cov[gy + sy0:gy + sy1, gx + sx0:gx + sx1] = 1.0 - (1.0 - dst) * (1.0 - a)
    return cov, (x0, y0, x1, y1)

def colar(base, camada, caixa):
    x0, y0, x1, y1 = caixa
    base[y0:y1, x0:x1] = camada
    return base

# ---------------------------------------------------------------- render(t)
def render_frame(t, eventos, cfg, forcar_repouso=False, devolver_alfa_texto=False):
    runs = construir_runs()
    ev = {k: v["t"] for k, v in eventos.items() if not k.startswith("_")}
    trans = eventos["transicao_estado"]
    noite = 1.0 if forcar_repouso else smooth((t - trans["t"]) / trans.get("duracao_s", 1.25))
    img = _BG_A * (1 - noite) + _BG_B * noite
    alfa_texto = np.zeros((H, W), np.float32) if devolver_alfa_texto else None

    def registrar_alfa(masc, caixa):
        if alfa_texto is not None and masc is not None:
            x0, y0, x1, y1 = caixa
            dst = alfa_texto[y0:y1, x0:x1]
            alfa_texto[y0:y1, x0:x1] = 1.0 - (1.0 - dst) * (1.0 - masc)

    # --- arco com video sintetico mascarado + sombra
    revela = 1.0 if forcar_repouso else ease_out(clamp01((t - ev["arco_revela"]) / 1.1))
    if revela > 0:
        masc, caixa = mascara_arco(revela)
        x0, y0, x1, y1 = caixa
        if cfg["sombra"]["ativa"]:
            img = aplicar_sombra(img, masc, caixa, cfg["sombra"],
                                 cor("#2a1a12") if noite < 0.5 else cor("#04141a"))
        tex = textura_sintetica(t, x1 - x0, y1 - y0, noite)
        img[y0:y1, x0:x1] = compor_sobre(img[y0:y1, x0:x1], tex, masc)
        # moldura fina do arco
        erodida = np.asarray(Image.fromarray((masc * 255).astype(np.uint8))
                             .filter(ImageFilter.GaussianBlur(3)), np.float32) / 255.0
        anel = np.clip(masc - np.clip(erodida * 1.6 - 0.6, 0, 1), 0, 1)
        cor_anel = cor("#fff8e7") * (1 - noite) + cor("#e9b44c") * noite
        img[y0:y1, x0:x1] = compor_sobre(img[y0:y1, x0:x1],
                                         np.broadcast_to(cor_anel, (y1-y0, x1-x0, 3)), anel)

    # --- eyebrow (palavra)
    masc, caixa = mascara_run(runs["eyebrow"], t, ev["arco_revela"] + 0.25, "palavra",
                              0.18, 0.5, 26, runs["eyebrow"].coords_ref, forcar_repouso)
    if masc is not None:
        registrar_alfa(masc, caixa)
        c = cor("#c8552e") * (1 - noite) + cor("#e9b44c") * noite
        x0, y0, x1, y1 = caixa
        img[y0:y1, x0:x1] = compor_sobre(img[y0:y1, x0:x1],
                                         np.broadcast_to(c, (y1-y0, x1-x0, 3)), masc)

    # --- heroi: cluster + fonte variavel + textura dentro dos glifos + displacement
    wght_h = 650 if forcar_repouso else wght_animado(t, ev["heroi_entra"], 3.4, 420, 880, 650)
    masc, caixa = mascara_run(runs["heroi"], t, ev["heroi_entra"], "cluster",
                              0.09, 0.55, 64,
                              coords_com_wght(runs["heroi"].coords_ref, wght_h),
                              forcar_repouso)
    if masc is not None:
        registrar_alfa(masc, caixa)
        x0, y0, x1, y1 = caixa
        if cfg["sombra"]["ativa"]:
            img = aplicar_sombra(img, masc, caixa, cfg["sombra"],
                                 cor("#173f3a") if noite < 0.5 else cor("#02090c"), 0.8)
        tex = textura_sintetica(t * 1.15, x1 - x0, y1 - y0, noite * 0.55, fase=2.0, sol_x=0.8)
        if cfg["displacement"]["ativa"] and not forcar_repouso:
            pulso = math.exp(-max(0.0, t - ev["pulso_displacement"]) * 1.6) \
                if t >= ev["pulso_displacement"] else 0.0
            repouso_f = clamp01((8.8 - t) / 1.0)
            amp = (cfg["displacement"]["amplitude_base_px"] +
                   cfg["displacement"]["amplitude_pulso_px"] * pulso) * repouso_f
            tex = deslocar_x(tex, amp, cfg["displacement"]["frequencia"], t,
                             cfg["displacement"]["velocidade"])
        # contorno escuro fino atras do preenchimento (legibilidade)
        contorno = np.asarray(Image.fromarray((masc * 255).astype(np.uint8))
                              .filter(ImageFilter.GaussianBlur(2)), np.float32) / 255.0
        img[y0:y1, x0:x1] = compor_sobre(
            img[y0:y1, x0:x1],
            np.broadcast_to(cor("#173f3a") * (1 - noite) + cor("#f6ead2") * noite,
                            (y1-y0, x1-x0, 3)), np.clip(contorno * 1.4 - 0.25, 0, 1))
        img[y0:y1, x0:x1] = compor_sobre(img[y0:y1, x0:x1], tex, masc)

    # --- frase: palavra + wght animado layout fixo
    wght_f = 600 if forcar_repouso else wght_animado(t, ev["frase_palavras"], 6.0, 350, 820, 600)
    coords_f = coords_com_wght(runs["frase1"].coords_ref, wght_f)
    passo = eventos["frase_palavras"].get("passo_palavra_s", 0.3125)
    cor_frase = cor("#173f3a") * (1 - noite) + cor("#f6ead2") * noite
    offset = 0
    for nome in ("frase1", "frase2"):
        run = runs[nome]
        masc, caixa = mascara_run(run, t, ev["frase_palavras"], "palavra",
                                  passo, 0.45, 34, coords_f, forcar_repouso,
                                  palavra_offset=offset)
        offset += run.n_palavras
        if masc is not None:
            registrar_alfa(masc, caixa)
            x0, y0, x1, y1 = caixa
            img[y0:y1, x0:x1] = compor_sobre(
                img[y0:y1, x0:x1], np.broadcast_to(cor_frase, (y1-y0, x1-x0, 3)), masc)

    # --- assinatura Caveat: cluster
    masc, caixa = mascara_run(runs["assinatura"], t, ev["assinatura_entra"], "cluster",
                              0.055, 0.5, 30, runs["assinatura"].coords_ref, forcar_repouso)
    if masc is not None:
        registrar_alfa(masc, caixa)
        c = cor("#c8552e") * (1 - noite) + cor("#e9b44c") * noite
        x0, y0, x1, y1 = caixa
        img[y0:y1, x0:x1] = compor_sobre(img[y0:y1, x0:x1],
                                         np.broadcast_to(c, (y1-y0, x1-x0, 3)), masc)

    # --- rodape
    masc, caixa = mascara_run(runs["rodape"], t, 8.2, "palavra", 0.08, 0.6, 12,
                              runs["rodape"].coords_ref, forcar_repouso)
    if masc is not None:
        registrar_alfa(masc * 0.55, caixa)
        c = cor("#173f3a") * (1 - noite) + cor("#f6ead2") * noite
        x0, y0, x1, y1 = caixa
        img[y0:y1, x0:x1] = compor_sobre(img[y0:y1, x0:x1],
                                         np.broadcast_to(c, (y1-y0, x1-x0, 3)), masc * 0.55)

    # --- grao (blend overlay) + vinheta: controles independentes
    if cfg["grao_blend"]["ativa"]:
        g = _GRAO[..., None]; op = cfg["grao_blend"]["opacidade"]
        overlay = np.where(img < 0.5, 2 * img * g, 1 - 2 * (1 - img) * (1 - g))
        img = img * (1 - op) + overlay * op
    if cfg["vinheta"]["ativa"]:
        img = img * (1 - cfg["vinheta"]["forca"] * _VINHETA[..., None])

    frame = (np.clip(img, 0, 1) * 255).round().astype(np.uint8)
    if devolver_alfa_texto:
        return frame, (np.clip(alfa_texto, 0, 1) * 255).round().astype(np.uint8)
    return frame

def carregar_config():
    eventos = json.loads((ROOT / "config" / "eventos.json").read_text())
    cfg = json.loads((ROOT / "config" / "cena.json").read_text())
    return eventos, cfg

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--verificar-fontes":
        # So o gate (sem helper/render): resolve a raiz e confere os hashes.
        try:
            info = verificar_fontes()
        except FonteError as e:
            print(f"FALHA fontes: {e}", file=sys.stderr)
            sys.exit(1)
        print(f"raiz das fontes: {RAIZ_FONTES} (via {_ORIGEM_RAIZ_FONTES})")
        for nome, d in info.items():
            print(f"OK {nome}: {d['caminho']} {d['bytes']} bytes sha256={d['sha256']}")
        sys.exit(0)
    eventos, cfg = carregar_config()
    t = float(sys.argv[1]) if len(sys.argv) > 1 else 5.0
    out = sys.argv[2] if len(sys.argv) > 2 else "/tmp/etapa3_frame.png"
    Image.fromarray(render_frame(t, eventos, cfg)).save(out)
    print(f"OK t={t} -> {out} stats={_stats}")
