# Corpus-level tokenizer diagnostics for eight Southeast Asian languages (Python standard library only).
import re, json, glob, unicodedata
from collections import Counter, defaultdict
from probe import tok_rouge_default, tok_ws, tok_regex, strip_diacritics

NAMES = {'id': 'Indonesian', 'ms': 'Malay', 'tl': 'Filipino', 'vi': 'Vietnamese', 'th': 'Thai', 'lo': 'Lao', 'km': 'Khmer', 'my': 'Burmese'}
def is_wordchar(c):           # letters, combining marks, digits
    return unicodedata.category(c)[0] in 'LMN'
def clean(text):              # drop Wikipedia section markup lines such as '== History =='
    return '\n'.join(l for l in text.splitlines() if not l.strip().startswith('=='))

rows = {}
for lang in NAMES:
    text = unicodedata.normalize('NFC', '\n'.join(clean(open(f, encoding='utf8').read()) for f in sorted(glob.glob(f'corpus/{lang}_*.txt'))))
    wc = [c for c in text if is_wordchar(c)]
    ws = tok_ws(text); de = tok_rouge_default(text); rx = tok_regex(text)
    marks = sum(unicodedata.category(c) in ('Mn', 'Mc') for c in wc)
    nfkc_changed = sum(unicodedata.normalize('NFKC', c) != c for c in wc)
    # word types: whitespace tokens with punctuation stripped, lower-cased, letters/marks only
    types = {re.sub(r'[^\ẁ-ͯ฀-໿က-႟ក-៿]', '', t) for t in ws}
    types = {t for t in types if t and any(unicodedata.category(c)[0] == 'L' for c in t)}
    keyed = defaultdict(set)
    empty = 0
    for t in types:
        k = tuple(tok_rouge_default(t))
        if not k: empty += 1; continue
        keyed[k].add(t)
    nonempty = len(types) - empty
    collide = sum(len(v) for v in keyed.values() if len(v) > 1)
    stripped = defaultdict(set)
    for t in types: stripped[strip_diacritics(t)].add(t)
    strip_coll = sum(len(v) for v in stripped.values() if len(v) > 1)
    rows[lang] = dict(
        language=NAMES[lang], chars=len(wc), ws_tokens=len(ws), word_types=len(types),
        chars_per_ws_token=len(wc) / max(1, len(ws)),
        retention_default=sum(len(t) for t in de) / max(1, len(wc)),
        frag_default=len(de) / max(1, len(ws)), frag_regex=len(rx) / max(1, len(ws)),
        mark_share=marks / max(1, len(wc)),
        nfd_expansion=len(unicodedata.normalize('NFD', ''.join(wc))) / max(1, len(wc)),
        nfkc_change=nfkc_changed / max(1, len(wc)),
        utf8_bytes_per_char=len(''.join(wc).encode()) / max(1, len(wc)),
        empty_type_rate=empty / max(1, len(types)),
        collision_rate=collide / max(1, nonempty),
        strip_collision_rate=strip_coll / max(1, len(types)))
json.dump(rows, open('corpus_results.json', 'w'), ensure_ascii=False, indent=1)
hdr = ['language','chars','ws_tokens','word_types','chars_per_ws_token','retention_default','frag_default','frag_regex','mark_share','nfd_expansion','nfkc_change','utf8_bytes_per_char','empty_type_rate','collision_rate','strip_collision_rate']
print('\t'.join(h[:10] for h in hdr))
for r in rows.values():
    print('\t'.join((f'{r[h]:.3f}' if isinstance(r[h], float) else str(r[h])) for h in hdr))
