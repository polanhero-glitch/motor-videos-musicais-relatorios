#!/usr/bin/env python3
import json
from pathlib import Path
BASE = Path.home()/"workspace/motor-validacao/experimento-2"
d = json.loads((BASE/"inventario/fontes.json").read_text(encoding="utf-8"))
cand = d["candidatas"]
def short(p): return p.replace("/home/hatch/", "~/")
def lic(c):
    ev = c["licenca_evidencia"]
    if isinstance(ev, str): return "licença não confirmada"
    # resume: OFL se name13/arquivo diz
    txt = " ".join(ev)
    if "SIL Open Font License, Version 1.1" in txt or "OFL" in txt: return "SIL OFL 1.1 (evidência em fontes.json)"
    return "com evidência (ver fontes.json)"
def feats(c):
    g = [f for f in c.get("features",{}).get("GSUB",[]) if f in ("liga","dlig","ccmp")]
    p = [f for f in c.get("features",{}).get("GPOS",[]) if f in ("kern","mark","mkmk")]
    return ",".join(g+p) or "—"
def axes(c):
    if not c.get("eixos_variaveis"): return "—"
    return "; ".join(f"{a['tag']} {a['min']:g}–{a['max']:g} (def {a['default']:g})" for a in c["eixos_variaveis"])

var = [c for c in cand if c.get("eixos_variaveis")]
var_pt = [c for c in var if c["cobertura_corpus"]["presentes"] == c["cobertura_corpus"]["total_codepoints_corpus_sem_espaco"]]
completas = [c for c in cand if c["cobertura_corpus"]["presentes"] == c["cobertura_corpus"]["total_codepoints_corpus_sem_espaco"]]

L = []
L.append("# Inventário de fontes — Frente A, Experimento 2 (núcleo tipográfico)\n")
L.append(f"Gerado em {d['gerado_em']} por `scripts/inventario.py` (somente leitura fora da pasta isolada; nada instalado/baixado).\n")
L.append("## Varredura\n")
L.append(f"- Raízes: {', '.join(short(r) for r in d['raizes_varridas'])} (workspace inteiro inclui biblioteca MPB, `~/workspace/tools`, venvs e node_modules).")
L.append(f"- Arquivos de fonte: **{d['total_arquivos_fonte']}** — formatos (tag sfnt): {d['por_formato']} (`\\x00\\x01\\x00\\x00`=TrueType, wOF2/wOFF, ttcf=coleção).")
L.append(f"- **Fontes variáveis (tabela `fvar`): {d['total_variaveis_fvar']} arquivos.** O plano §6.3 dizia \"nenhuma fonte variável instalada\" — verdade só para `/usr/share/fonts` (varredura do sistema); no workspace há variáveis na biblioteca do MPB, no Blender, na Vila e em node_modules. Logo **não é preciso pedir/baixar fonte variável** para começar o E6 (ver ressalvas de licença/cobertura abaixo).")
L.append(f"- Candidatas detalhadas: {len(cand)} — critério: {d['criterio_candidatas']}.")
L.append(f"- Cobertura do corpus: {len(completas)}/{len(cand)} candidatas cobrem os {cand[0]['cobertura_corpus']['total_codepoints_corpus_sem_espaco']} codepoints do corpus (NFC + combinantes U+0301/0302/0303/0308/0327, sem espaço; `dados/corpus.json`). Cobertura é presença no cmap — **não** prova shaping/posicionamento de marca (isso é fase 1/E2).")
L.append("- Licença: só registrada com evidência (arquivo OFL/licença vizinho com conteúdo de fonte, name ID 13, ou copyright do pacote Debian). Sem evidência = \"licença não confirmada\", nunca presumida pelo nome.\n")

L.append("## Fontes variáveis com cobertura PT completa do corpus (candidatas diretas ao E6)\n")
L.append("| Fonte (nome interno) | Versão | Eixos | Features-chave | Licença | Arquivo |")
L.append("|---|---|---|---|---|---|")
for c in sorted(var_pt, key=lambda x: x["caminho"]):
    n = c.get("nome_interno") or {}
    L.append(f"| {n.get('familia')} | {n.get('versao_name')} | {axes(c)} | {feats(c)} | {lic(c)} | `{short(c['caminho'])}` |")
L.append("\nDestaques: **Montserrat/Nunito/Oswald [wght]** (sans, `liga`+`kern`+`mark`), **Fraunces [SOFT,WONK,opsz,wght]** e **Bodoni Moda [opsz,wght]** (serifada/display citada no plano), **Caveat [wght]** (manuscrita, p/ T-TIP-14), **Bricolage Grotesque [opsz,wdth,wght]** (única com `wdth` latino; sem `liga`), **Inter Variable** do Blender (opsz+wght, cobertura completa, mas **sem `liga`** — só `dlig`; woff2). Atenção: defaults de eixo incomuns em algumas (Montserrat def wght=100, Fraunces def wght=900/WONK=1, Bricolage def no máximo) — registrar coordenadas explicitamente na prova, não confiar no default.\n")

L.append("## Fontes variáveis sem cobertura PT completa (não servem ao corpus sozinhas)\n")
L.append("| Fonte | Cobertura | Faltantes (ex.) | Licença | Arquivo |")
L.append("|---|---|---|---|---|")
for c in sorted([c for c in var if c not in var_pt], key=lambda x: x["caminho"]):
    n = c.get("nome_interno") or {}; cov = c["cobertura_corpus"]
    L.append(f"| {n.get('familia')} | {cov['presentes']}/{cov['total_codepoints_corpus_sem_espaco']} | {', '.join(cov['faltantes'][:4])} | {lic(c)} | `{short(c['caminho'])}` |")
L.append("\nInclui subsets Inter de node_modules (latin sem combinantes U+0301/0302/0303/0327; demais subsets sem latino), Noto variáveis de outros scripts do Blender, Libre Caslon Text (sem combinantes) e Readex Pro. Os subsets Inter do `rea/node_modules` e o Readex Pro estão com **licença não confirmada** — não usar sem registrar licença (E7).\n")

L.append("## Candidatas estáticas do plano §7.3 (sistema) + Poppins\n")
L.append("| Fonte | Versão | Cobertura | Features-chave | Licença | SHA-256 (início) | Arquivo |")
L.append("|---|---|---|---|---|---|---|")
for c in cand:
    if c.get("eixos_variaveis"): continue
    if not (c["caminho"].startswith("/usr/") or "poppins" in c["caminho"].lower()): continue
    n = c.get("nome_interno") or {}; cov = c["cobertura_corpus"]
    L.append(f"| {n.get('familia')} {n.get('subfamilia') or ''} | {n.get('versao_name')} | {cov['presentes']}/{cov['total_codepoints_corpus_sem_espaco']} | {feats(c)} | {lic(c)} | `{c['sha256'][:16]}…` | `{short(c['caminho'])}` |")
L.append("\nConfirma o plano: Noto Sans/Serif e DejaVu com `liga`; Liberation **sem `liga`** (só `dlig`) — controle de ausência de ligadura.\n")

L.append("## Biblioteca de fontes do MPB (estáticas, detalhe completo em fontes.json)\n")
mpb = [c for c in cand if "/biblioteca/fontes/" in c["caminho"] and not c.get("eixos_variaveis")]
L.append(f"{len(mpb)} arquivos estáticos detalhados; {sum(1 for c in mpb if c['cobertura_corpus']['presentes']==c['cobertura_corpus']['total_codepoints_corpus_sem_espaco'])} com cobertura completa do corpus. Tabela resumida (nome, cobertura, features, licença); caminho/hash/tabelas completos em `fontes.json`.\n")
L.append("| Fonte | Cobertura | Features-chave | Licença |")
L.append("|---|---|---|---|")
for c in sorted(mpb, key=lambda x: x["caminho"]):
    n = c.get("nome_interno") or {}; cov = c["cobertura_corpus"]
    L.append(f"| {n.get('familia')} ({Path(c['caminho']).name}) | {cov['presentes']}/{cov['total_codepoints_corpus_sem_espaco']} | {feats(c)} | {lic(c)} |")
L.append("\n## Notas\n")
L.append("- Tabelas OpenType completas (GSUB/GPOS/fvar/gvar/HVAR etc.), glifos nomeados de ligadura (fi/fl/ffi), eixos, instâncias, hash SHA-256 integral, nome interno e evidência de licença de cada candidata: `inventario/fontes.json`. Inventário resumido de **todos** os arquivos varridos (caminho/bytes/SHA-256/formato/variável): campo `inventario_completo_resumo` do mesmo JSON.")
L.append("- `gvar`/`HVAR` presentes nas variáveis TrueType da biblioteca MPB (conferir por fonte em fontes.json); Inter/Noto do Blender são woff2 (HarfBuzz/FreeType leem woff2? FreeType não abre woff2 diretamente — rota A precisaria descomprimir/converter ou usar outra cópia; Montserrat etc. em TTF não têm esse problema).")
L.append("- Nenhum pedido de fonte variável foi gerado: já existem variáveis licenciadas (OFL com evidência) com cobertura PT completa no workspace.")
(BASE/"inventario/fontes.md").write_text("\n".join(L)+"\n", encoding="utf-8")
print("fontes.md", len(var), "variaveis,", len(var_pt), "com cobertura completa")
