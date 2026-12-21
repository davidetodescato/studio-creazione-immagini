#!/usr/bin/env python3
"""Conta i token veri di una sessione di Claude Code, agente per agente.

Legge le trascrizioni che Claude Code salva in ~/.claude/projects/<progetto>/
(un file .jsonl per sessione, più i subagenti: nella cartella <sessione>/subagents/
oppure, nelle versioni più vecchie, come righe «isSidechain» dentro la sessione).
Non manda niente fuori dal computer e non usa librerie esterne.

Esempi
  python3 strumenti/conta-token.py ~/.claude/projects/<progetto> --ultima
  python3 strumenti/conta-token.py <sessione>.jsonl --json W49.json
  python3 strumenti/conta-token.py --confronta W48.json W49.json

Colonne
  TOKEN   letti + scritti dall'agente (input, cache compresa, più output)
  CACHE   quota dei token letti che arriva dalla cache (costa molto meno)
  RESOC.  token dell'ultima risposta dell'agente: quanto pesa il resoconto
          che torna alla Regia. Con i resoconti di una riga sta sotto i 200.
"""
import argparse
import json
import sys
from pathlib import Path


def leggi_righe(file):
    with open(file, encoding="utf-8", errors="replace") as f:
        for riga in f:
            riga = riga.strip()
            if not riga:
                continue
            try:
                yield json.loads(riga)
            except json.JSONDecodeError:
                continue


def nuovo_agente(nome):
    return {"nome": nome, "input": 0, "cache_scritta": 0, "cache_letta": 0,
            "output": 0, "ultima_risposta": 0, "_visti": set()}


def aggiungi(agente, voce):
    msg = voce.get("message") or {}
    uso = msg.get("usage")
    if voce.get("type") != "assistant" or not uso:
        return
    # La stessa risposta può comparire su più righe (una per blocco): si conta una volta.
    chiave = msg.get("id") or voce.get("requestId") or voce.get("uuid")
    if chiave in agente["_visti"]:
        return
    agente["_visti"].add(chiave)
    agente["input"] += uso.get("input_tokens", 0) or 0
    agente["cache_scritta"] += uso.get("cache_creation_input_tokens", 0) or 0
    agente["cache_letta"] += uso.get("cache_read_input_tokens", 0) or 0
    agente["output"] += uso.get("output_tokens", 0) or 0
    agente["ultima_risposta"] = uso.get("output_tokens", 0) or 0


def etichetta(file_o_voci, ripiego):
    """Il nome dell'agente: il suo tipo se c'è, altrimenti l'inizio del compito ricevuto."""
    for voce in file_o_voci:
        for campo in ("agentType", "subagent_type", "agentName"):
            if voce.get(campo):
                return str(voce[campo])
        if voce.get("type") == "user":
            contenuto = (voce.get("message") or {}).get("content")
            if isinstance(contenuto, list):
                contenuto = " ".join(c.get("text", "") for c in contenuto if isinstance(c, dict))
            if isinstance(contenuto, str) and contenuto.strip():
                testo = " ".join(contenuto.split())
                return testo[:26] + ("…" if len(testo) > 26 else "")
    return ripiego


def analizza_sessione(file):
    file = Path(file)
    voci = list(leggi_righe(file))
    principale = nuovo_agente("regia (principale)")
    laterali = {}
    for voce in voci:
        if voce.get("isSidechain"):
            aid = voce.get("agentId") or voce.get("sessionId") or "subagente"
            laterali.setdefault(aid, []).append(voce)
        else:
            aggiungi(principale, voce)
    agenti = [principale]
    for i, (aid, gruppo) in enumerate(laterali.items(), 1):
        a = nuovo_agente(etichetta(gruppo, f"subagente {i}"))
        for v in gruppo:
            aggiungi(a, v)
        agenti.append(a)
    cartella = file.with_suffix("") / "subagents"
    if cartella.is_dir():
        for i, sub in enumerate(sorted(cartella.glob("*.jsonl")), len(agenti)):
            gruppo = list(leggi_righe(sub))
            a = nuovo_agente(etichetta(gruppo, sub.stem))
            for v in gruppo:
                aggiungi(a, v)
            agenti.append(a)
    agenti = [a for a in agenti if a["_visti"]]
    for a in agenti:
        del a["_visti"]
        letti = a["input"] + a["cache_scritta"] + a["cache_letta"]
        a["letti"] = letti
        a["totale"] = letti + a["output"]
        a["cache_pct"] = round(100 * a["cache_letta"] / letti) if letti else 0
    return {"sessione": file.stem, "agenti": agenti,
            "totale": sum(a["totale"] for a in agenti),
            "subagenti": max(0, len(agenti) - 1)}


def trova_sessioni(percorso, ultima):
    p = Path(percorso).expanduser()
    if p.is_file():
        return [p]
    # Solo i file di sessione: quelli dentro «subagents» si leggono insieme alla loro sessione.
    sessioni = [f for f in p.glob("*.jsonl")] or [f for f in p.rglob("*.jsonl") if "subagents" not in f.parts]
    sessioni.sort(key=lambda f: f.stat().st_mtime)
    return sessioni[-1:] if ultima else sessioni


def n(x):
    return f"{x:,}".replace(",", ".")


def stampa(rep):
    print(f"Sessione  {rep['sessione']}")
    print(f"{'AGENTE':<26}{'TOKEN':>11}{'CACHE':>8}{'RESOC.':>8}")
    for i, a in enumerate(rep["agenti"]):
        resoc = "–" if i == 0 else n(a["ultima_risposta"])
        print(f"{a['nome'][:25]:<26}{n(a['totale']):>11}{str(a['cache_pct']) + '%':>8}{resoc:>8}")
    letti = sum(a["letti"] for a in rep["agenti"])
    cache = sum(a["cache_letta"] for a in rep["agenti"])
    print("─" * 53)
    print(f"{'Totale':<26}{n(rep['totale']):>11}{(str(round(100 * cache / letti)) if letti else '0') + '%':>8}")
    print(f"{'Subagenti':<26}{rep['subagenti']:>11}")
    lunghi = [a["nome"] for a in rep["agenti"][1:] if a["ultima_risposta"] > 200]
    if lunghi:
        print(f"\nResoconti oltre 200 token ({len(lunghi)}): il contratto di una riga non è rispettato.")
    print()


def confronta(a_file, b_file):
    a = json.loads(Path(a_file).read_text(encoding="utf-8"))
    b = json.loads(Path(b_file).read_text(encoding="utf-8"))
    ta = sum(r["totale"] for r in a)
    tb = sum(r["totale"] for r in b)
    sa = sum(r["subagenti"] for r in a)
    sb = sum(r["subagenti"] for r in b)
    print(f"{'':<12}{Path(a_file).stem:>14}{Path(b_file).stem:>14}")
    print(f"{'Token':<12}{n(ta):>14}{n(tb):>14}")
    print(f"{'Subagenti':<12}{sa:>14}{sb:>14}")
    if ta:
        d = round(100 * (tb - ta) / ta)
        print(f"\nDifferenza: {d:+d}% token" if d else "\nDifferenza: nessuna")


def main():
    ap = argparse.ArgumentParser(description="Conta i token di una sessione di Claude Code, agente per agente.")
    ap.add_argument("percorso", nargs="?", help="cartella del progetto in ~/.claude/projects oppure un file .jsonl")
    ap.add_argument("--ultima", action="store_true", help="solo la sessione più recente")
    ap.add_argument("--json", metavar="FILE", help="salva il conto in JSON, per confrontarlo dopo")
    ap.add_argument("--confronta", nargs=2, metavar=("PRIMA", "DOPO"), help="confronta due file salvati con --json")
    arg = ap.parse_args()
    if arg.confronta:
        confronta(*arg.confronta)
        return
    if not arg.percorso:
        ap.error("indica la cartella delle sessioni o un file .jsonl")
    sessioni = trova_sessioni(arg.percorso, arg.ultima)
    if not sessioni:
        sys.exit("Nessuna sessione trovata.")
    report = [analizza_sessione(s) for s in sessioni]
    report = [r for r in report if r["agenti"]]
    for r in report:
        stampa(r)
    if arg.json:
        Path(arg.json).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Salvato in {arg.json}")


if __name__ == "__main__":
    main()
