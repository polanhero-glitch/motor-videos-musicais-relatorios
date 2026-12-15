"""Auditoria Fase 3B (script NOVO, separado do script congelado da Fase 3A).
Não altera parâmetros congelados para melhorar resultado: só mede sensibilidade
e gera log por quadro com a regra original."""
import json, csv, numpy as np, librosa

SR = 22050; HOP = int(SR * 0.010); WIN = int(SR * 0.046)
sources = {"mixagem": "/home/hatch/workspace/motor-validacao/e4-nh/clipe_chove_chuva_26p2_51p2.wav",
           "stem": "/home/hatch/workspace/motor-validacao/sin06-fase1/stem_vocal.wav"}
events = [("chove#1", 2.42, 3.38, 3.66, 3.3), ("chuva#1 prolongado", 3.66, 4.34, 5.96, 5.6),
          ("chove#2", 5.96, 6.28, 6.52, 6.5), ("sem", 6.52, 6.78, 6.90, 6.9),
          ("chuva#2 sem ref", 10.86, 11.54, 13.14, None),
          ("controle instrumental 0.5-2.0", 0.5, 0.5, 2.0, None)]

def features(path):
    y, sr = librosa.load(path, sr=SR, mono=True)
    f0, voiced, prob = librosa.pyin(y, fmin=65, fmax=600, sr=SR, hop_length=HOP, frame_length=2048)
    rms = librosa.feature.rms(y=y, frame_length=WIN, hop_length=HOP, center=True)[0]
    n = min(len(f0), len(rms))
    return y, f0[:n], voiced[:n], prob[:n], rms[:n]

def stable_mask(f0, max_std_st):
    n = len(f0); st = np.full(n, np.nan); ok = np.isfinite(f0) & (f0 > 0)
    st[ok] = 12 * np.log2(f0[ok] / 440.0)
    stable = np.zeros(n, bool)
    for i in range(n):
        w = st[max(0, i - 7):i + 8]; w = w[np.isfinite(w)]
        if len(w) >= 8 and np.std(w) <= max_std_st:
            stable[i] = True
    return stable

def last_continuous(t, cont, start, end, gap_stop_s):
    idx = np.where((t >= start) & (t <= end))[0]
    last = None; gap = 0.0
    for i in idx:
        if cont[i]:
            last = t[i]; gap = 0.0
        else:
            gap += HOP / SR
            if last is not None and gap > gap_stop_s:
                break
    return None if last is None else round(float(last), 3)

out = {"hop_amostras": HOP, "hop_s_exato": HOP / SR, "janela_pyin_s": 2048 / SR,
       "janela_rms_s": WIN / SR, "fontes": {}}
rows = []
for name, path in sources.items():
    y, f0, voiced, prob, rms = features(path)
    n = len(f0); t = np.arange(n) * HOP / SR
    floor = float(np.percentile(rms, 10)); thresh = floor * 10 ** (12 / 20)
    stable = stable_mask(f0, 1.5)
    cont = (voiced == True) & (prob >= 0.55) & stable & (rms >= thresh)
    for i in range(n):
        rows.append([name, i, round(float(t[i]), 4),
                     "" if not np.isfinite(f0[i]) else round(float(f0[i]), 1),
                     bool(voiced[i]), round(float(prob[i]), 3),
                     round(float(rms[i]), 6),
                     round(float(20 * np.log10(max(rms[i], 1e-12) / floor)), 1),
                     bool(stable[i]), bool(cont[i])])
    src = {"n_quadros": n, "piso_rms": floor, "limiar_rms": float(thresh),
           "quadros_continuos_total": int(cont.sum()),
           "quadros_vozeados_total": int((voiced == True).sum()),
           "f0_nan_total": int((~np.isfinite(f0)).sum()), "sensibilidade": {}}
    # sensibilidade: variar UM parâmetro por vez, sem escolher melhor
    variants = {}
    for p in (0.40, 0.55, 0.70):
        variants[f"prob>={p}"] = (voiced == True) & (prob >= p) & stable & (rms >= thresh)
    for db in (6, 12, 20, 40):
        variants[f"rms>={db}dB"] = (voiced == True) & (prob >= 0.55) & stable & (rms >= floor * 10 ** (db / 20))
    for s in (1.0, 1.5, 3.0):
        variants[f"estab<={s}st"] = (voiced == True) & (prob >= 0.55) & stable_mask(f0, s) & (rms >= thresh)
    for vname, vcont in variants.items():
        src["sensibilidade"][vname] = {
            ev: last_continuous(t, vcont, (0.5 if "controle" in ev else fim),
                                (2.0 if "controle" in ev else min(prox + 0.2, fim + 2.0)), 0.250)
            for ev, ini, fim, prox, ref in events}
    for gap_stop in (0.120, 0.250, 0.400):
        src["sensibilidade"][f"lacuna_parada>{gap_stop}s"] = {
            ev: last_continuous(t, cont, (0.5 if "controle" in ev else fim),
                                (2.0 if "controle" in ev else min(prox + 0.2, fim + 2.0)), gap_stop)
            for ev, ini, fim, prox, ref in events}
    # teste lexical: limitar continuidade pela próxima âncora CTC (início da próxima palavra)
    lex = []
    for ev, ini, fim, prox, ref in events:
        if "controle" in ev:
            continue
        nucleo = last_continuous(t, cont, fim, min(prox + 0.2, fim + 2.0), 0.250)
        candidato = None if nucleo is None else min(nucleo, prox)
        lex.append({"evento": ev, "ctc_fim_B0": fim, "proxima_ancora_ctc_inicio": prox,
                    "fim_nucleo_continuidade": nucleo,
                    "candidato_fim_lexical_limitado": candidato,
                    "ref_fim_angelo": ref,
                    "conflito": bool(nucleo is not None and nucleo > prox)})
    src["teste_lexical"] = lex
    out["fontes"][name] = src

with open("/home/hatch/workspace/motor-validacao/sin06-fase3b/log_quadros_fase3a.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["fonte", "quadro", "tempo_s", "f0_hz", "vozeado", "prob_vozeamento",
                "rms", "rms_db_rel_piso", "f0_estavel", "continuo_regra_congelada"])
    w.writerows(rows)
json.dump(out, open("/home/hatch/workspace/motor-validacao/sin06-fase3b/auditoria.json", "w"),
          ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
