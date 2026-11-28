# Discrimination margins, Eq. (6): score(correct paraphrase) - score(meaning-reversed), per language and metric.
# Reads probe_results.json written by probe.py and writes probe_margins.json (values rounded to two decimals).
import json

METRICS = ['r1_default', 'r1_ws', 'r1_rx', 'r1_seg', 'chrf']
CORRECT = 'C1 correct paraphrase'
REVERSED = 'C2 meaning reversed (before meals)'

rows = json.load(open('probe_results.json', encoding='utf8'))
margins = {}
for lang in dict.fromkeys(r['lang'] for r in rows):
    pos = next(r for r in rows if r['lang'] == lang and r['cand'] == CORRECT)
    neg = next(r for r in rows if r['lang'] == lang and r['cand'] == REVERSED)
    margins[lang] = {m: round(pos[m] - neg[m], 2) for m in METRICS}
json.dump(margins, open('probe_margins.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
for lang, d in margins.items():
    print(lang, d)
