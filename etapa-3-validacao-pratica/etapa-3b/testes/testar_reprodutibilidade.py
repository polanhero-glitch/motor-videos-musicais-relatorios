#!/usr/bin/env python3
"""Teste da correcao de reprodutibilidade da Etapa 3B (gate de fontes).

Casos:
 1. positivo via MOTOR_FONTES_RAIZ -> biblioteca real do workspace;
 2. positivo via default relativo: clone limpo em /tmp (codigo+config
    copiados, fontes em fontes/), SEM a variavel de ambiente;
 3. negativo hash: 1 byte alterado (mesmo tamanho) -> falha explicita;
 4. negativo ausente: raiz inexistente -> falha explicita com a dica;
 5. negativo tamanho: fonte truncada -> falha explicita;
 6. clone limpo de verdade: compila glyphid_var no clone do caso 2 e
    renderiza o frame t=5.0 so com o default relativo; pixels conferidos
    contra frames/chave_t5.00_frase.png do pacote da Etapa 3;
 7. nenhum caminho absoluto /home/hatch em codigo/ + config/.

Exit 0 so se tudo passar. Uso: python3 testes/testar_reprodutibilidade.py
"""
import hashlib, os, shutil, subprocess, sys, tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent          # etapa-3b/
BIBLIOTECA = Path.home() / "workspace/mpb-projeto/projeto/MPB/biblioteca/fontes"
PACOTE = RAIZ / "pacote-etapa3"
falhas = []

def checa(nome, ok, detalhe=""):
    print(f"[{'OK ' if ok else 'FALHA'}] {nome}" + (f": {detalhe}" if detalhe else ""))
    if not ok:
        falhas.append(nome)

def roda_gate(codigo_dir, env_extra):
    env = {k: v for k, v in os.environ.items() if k != "MOTOR_FONTES_RAIZ"}
    env.update(env_extra)
    return subprocess.run([sys.executable, str(codigo_dir / "cena.py"), "--verificar-fontes"],
                          capture_output=True, text=True, env=env)

def monta_clone(destino, com_fontes=True):
    shutil.copytree(RAIZ / "codigo", destino / "codigo")
    shutil.copytree(RAIZ / "config", destino / "config")
    if com_fontes:
        for sub in ("montserrat", "fraunces", "caveat"):
            (destino / "fontes" / sub).mkdir(parents=True)
            for ttf in (BIBLIOTECA / sub).glob("*.ttf"):
                # so a fonte declarada em config/fontes.json (sem as italicas)
                if "Italic" not in ttf.name:
                    shutil.copy2(ttf, destino / "fontes" / sub / ttf.name)
    return destino

with tempfile.TemporaryDirectory(prefix="etapa3b-teste-") as td:
    td = Path(td)

    # 1. positivo via variavel de ambiente (codigo real da etapa-3b)
    r = roda_gate(RAIZ / "codigo", {"MOTOR_FONTES_RAIZ": str(BIBLIOTECA)})
    checa("1 positivo env MOTOR_FONTES_RAIZ", r.returncode == 0
          and "OK montserrat" in r.stdout and "OK fraunces" in r.stdout
          and "OK caveat" in r.stdout, r.stdout.strip().splitlines()[0] if r.stdout else r.stderr)

    # 2. positivo via default relativo fontes/ num clone limpo, sem env
    clone = monta_clone(td / "clone")
    r = roda_gate(clone / "codigo", {})
    checa("2 positivo default relativo (clone limpo)", r.returncode == 0
          and str(clone / "fontes") in r.stdout, r.stdout.strip().splitlines()[0] if r.stdout else r.stderr)

    # 3. negativo: 1 byte alterado, mesmo tamanho
    clone_hash = monta_clone(td / "clone-hash")
    alvo = next((clone_hash / "fontes/caveat").glob("*.ttf"))
    dados = bytearray(alvo.read_bytes()); dados[100] ^= 0xFF
    alvo.write_bytes(bytes(dados))
    r = roda_gate(clone_hash / "codigo", {})
    checa("3 negativo hash divergente", r.returncode != 0
          and "fonte divergente: caveat" in r.stderr, r.stderr.strip()[:160])

    # 4. negativo: raiz ausente
    r = roda_gate(RAIZ / "codigo", {"MOTOR_FONTES_RAIZ": str(td / "nao-existe")})
    checa("4 negativo fonte ausente", r.returncode != 0
          and "fonte ausente" in r.stderr and "MOTOR_FONTES_RAIZ" in r.stderr,
          r.stderr.strip()[:160])

    # 5. negativo: fonte truncada (tamanho divergente)
    clone_trunc = monta_clone(td / "clone-trunc")
    alvo = next((clone_trunc / "fontes/montserrat").glob("*.ttf"))
    alvo.write_bytes(alvo.read_bytes()[:-10])
    r = roda_gate(clone_trunc / "codigo", {})
    checa("5 negativo tamanho divergente", r.returncode != 0
          and "fonte divergente: montserrat" in r.stderr, r.stderr.strip()[:160])

    # 6. clone limpo renderiza 1 frame so com o default relativo
    flags = subprocess.run(["pkg-config", "--cflags", "--libs", "harfbuzz", "freetype2"],
                           capture_output=True, text=True).stdout.split()
    comp = subprocess.run(["gcc", "-O2", "-o", str(clone / "codigo/glyphid_var"),
                           str(clone / "codigo/glyphid_var.c"), *flags, "-lm"],
                          capture_output=True, text=True)
    checa("6a compila helper no clone", comp.returncode == 0, comp.stderr.strip()[:160])
    if comp.returncode == 0:
        env = {k: v for k, v in os.environ.items() if k != "MOTOR_FONTES_RAIZ"}
        saida = td / "frame_t5.png"
        r = subprocess.run([sys.executable, str(clone / "codigo/cena.py"), "5.0", str(saida)],
                           capture_output=True, text=True, env=env)
        ok = r.returncode == 0 and saida.is_file()
        detalhe = r.stdout.strip() or r.stderr.strip()[:200]
        if ok:
            from PIL import Image
            import numpy as np
            a = np.asarray(Image.open(saida).convert("RGB"))
            b = np.asarray(Image.open(PACOTE / "frames/chave_t5.00_frase.png").convert("RGB"))
            iguais = a.shape == b.shape and bool((a == b).all())
            detalhe += (f" | pixels vs chave_t5.00: shape={a.shape} "
                        f"identicos={iguais} sha256_rgb={hashlib.sha256(a.tobytes()).hexdigest()[:16]}...")
            ok = iguais
        checa("6b render t=5.0 no clone == frame-chave da Etapa 3 (pixels)", ok, detalhe)

# 7. nenhum caminho absoluto da maquina original no codigo/config
absolutos = [str(p) for p in list((RAIZ / "codigo").glob("*.py")) + list((RAIZ / "config").glob("*.json"))
             if "/home/hatch" in p.read_text()]
checa("7 sem /home/hatch em codigo+config", not absolutos, ", ".join(absolutos))

print("\nRESULTADO:", "TODOS OK" if not falhas else f"FALHAS: {falhas}")
sys.exit(1 if falhas else 0)
