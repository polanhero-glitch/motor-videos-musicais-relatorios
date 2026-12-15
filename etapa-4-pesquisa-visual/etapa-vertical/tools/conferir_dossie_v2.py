#!/usr/bin/env python3
"""QA reproduzível do dossiê V2 (matriz P/E/L V001–V050).

Uso (a partir da raiz do repositório):
    python3 etapa-4-pesquisa-visual/etapa-vertical/tools/conferir_dossie_v2.py \
        etapa-4-pesquisa-visual/etapa-vertical/DOSSIE-PROVENIENCIA-V001-V050-REVISAO-PROPOSTA-V2.md

Confere apenas o registro documental: matriz de 50 IDs, listas P/E/L,
links relativos, sinalização do apêndice histórico e ocorrências semânticas
relevantes fora do apêndice. Não revalida P, não reexecuta URLs e não
produz evidência nova. Sai com código não-zero se qualquer asserção falhar.
"""
import pathlib
import re
import sys

p = pathlib.Path(sys.argv[1])
txt = p.read_text(encoding="utf-8")
falhas = []


def check(nome, cond, detalhe=""):
    print(f"{'OK  ' if cond else 'FALHA'} {nome}" + (f" — {detalhe}" if detalhe else ""))
    if not cond:
        falhas.append(nome)


# --- Matriz (seção 3) ---
sec3 = txt.split("## 3. Matriz")[1].split("## 4. Parte A")[0]
rows = re.findall(
    r"^\| (V0\d\d) \| comprovado \(delimitado\) \| [^|]+ \| ([^|]+) \| não localizada \|",
    sec3, re.M)
ids = [r[0] for r in rows]
check("matriz: 50 IDs únicos em ordem V001-V050",
      ids == [f"V{i:03d}" for i in range(1, 51)], f"{len(ids)} linhas")
comp = [i for i, e in rows if e.strip().startswith("comprovado")]
indet = [i for i, e in rows if e.strip().startswith("indeterminado")]
ind = [i for i, e in rows if e.strip().startswith("indício")]
check("P comprovado delimitado 50/50 (registro; não revalidado)", len(rows) == 50)
check("L não localizada 50/50", len(rows) == 50)
check("E V2 = 1 comprovado / 46 indício / 3 indeterminado",
      (len(comp), len(ind), len(indet)) == (1, 46, 3),
      f"comprovado={comp} indeterminado={indet}")
check("listas E sem sobreposição nem omissão",
      sorted(comp + ind + indet) == ids and len(set(comp + ind + indet)) == 50)

# --- Links relativos do documento inteiro ---
links = re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", txt)
rel = [l for l in links if not l.startswith(("http://", "https://", "mailto:"))]
broken = [l for l in rel if not (p.parent / l).exists()]
check("links relativos sem quebrados", not broken,
      f"{len(rel)} relativos; quebrados={broken}")

# --- Apêndice histórico sinalizado ---
check("aviso de abertura do apêndice presente", "AVISO DE ABERTURA" in txt)
avisos = txt.count("Fragmento histórico, superado — não vigente")
check("cinco avisos locais de fragmento", avisos == 5, f"{avisos} avisos")
titulos = len(re.findall(r"^### .*\(histórico, superado; ver matriz vigente\)$", txt, re.M))
check("cinco títulos de fragmento rebaixados e marcados", titulos == 5,
      f"{titulos} títulos")
colunas = txt.count("Estado histórico (superado — ver matriz vigente)")
check("coluna Estado renomeada nas cinco tabelas", colunas == 5,
      f"{colunas} ocorrências")

# --- Revisão semântica fora do apêndice ---
vigente = txt.split("## 8. Apêndice")[0]
for padrao, rotulo in [
    (r"12/35/3", "contagem antiga 12/35/3"),
    (r"3/44/3", "contagem antiga 3/44/3"),
    (r"20/27/3", "contagem antiga 20/27/3"),
    (r"32 comprovado", "contagem antiga 32 comprovado"),
    (r"P (foi )?revalidado(?! pela auditoria| nesta| nem)", "afirmação de P revalidado"),
    (r"autoria comprovada", "expressão 'autoria comprovada'"),
]:
    ocorr = [l.strip()[:160] for l in vigente.splitlines() if re.search(padrao, l)]
    print(f"INFO ocorrências fora do apêndice — {rotulo}: {len(ocorr)}")
    for o in ocorr:
        print(f"     | {o}")

print("RESULTADO:", "FALHAS: " + ", ".join(falhas) if falhas else "OK — todas as asserções passaram")
sys.exit(1 if falhas else 0)
