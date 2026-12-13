#!/usr/bin/env python3
import json, os, subprocess, sys
modo = os.environ["FAKE_MODO"]
entrada = sys.stdin.read()
proc = subprocess.run(['/home/hatch/workspace/motor-validacao/experimento-2/scripts/hb_shape'], input=entrada,
                      capture_output=True, text=True)
linhas = [l for l in proc.stdout.split("\n") if l]
if modo == "json_incompleto":
    print(linhas[0][: len(linhas[0]) // 2])          # corta no meio
elif modo == "campo_ausente":
    obj = json.loads(linhas[0]); del obj["glyphs"]; print(json.dumps(obj))
elif modo == "campo_glifo_ausente":
    obj = json.loads(linhas[0]); del obj["glyphs"][0]["x_advance"]
    print(json.dumps(obj))
elif modo == "glyph_zero":
    obj = json.loads(linhas[0]); obj["glyphs"][1]["glyph_id"] = 0
    print(json.dumps(obj))
elif modo == "sem_saida":
    pass                                             # exit 0, nenhuma linha
elif modo == "saida_extra":
    print(linhas[0]); print(linhas[0])               # 2 resultados p/ 1 entrada
elif modo == "id_trocado":
    obj = json.loads(linhas[0]); obj["id"] = "outro_id"; print(json.dumps(obj))
elif modo == "stderr_e_exit0":
    print(linhas[0]); print("linha invalida nf=3", file=sys.stderr)
elif modo == "exit_nao_zero":
    print(linhas[0]); sys.exit(7)
else:
    raise SystemExit(f"modo desconhecido {modo}")
