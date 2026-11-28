# Metric-sensitivity probe: how tokenisation choices change lexical scores across scripts.
import re, unicodedata, json
from collections import Counter

def tok_rouge_default(s):
    # Mirrors the default tokenizer of Google's rouge-score package (v0.1.2):
    # lowercase, replace every char outside [a-z0-9] by a space, keep [a-z0-9]+ tokens.
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return [t for t in s.split() if re.match(r"^[a-z0-9]+$", t)]
def tok_ws(s):                                # plain whitespace split after removing punctuation
    s = unicodedata.normalize("NFC", s.lower())
    return re.sub(r"[.,!?]", " ", s).split()
def tok_regex(s):                             # naive Unicode regex \w+ (Python re semantics)
    s = unicodedata.normalize("NFC", s.lower())
    return re.findall(r"\w+", s)
def tok_seg(s):                               # gold segmentation given with '|' or '_' joins
    s = unicodedata.normalize("NFC", s.lower())
    return [t for t in re.split(r"[|\s]+", re.sub(r"[.,]", "", s)) if t]

def rouge1_f(c, r):
    if not c or not r: return 0.0
    ov = sum((Counter(c) & Counter(r)).values())
    if ov == 0: return 0.0
    p, rc = ov/len(c), ov/len(r); return 2*p*rc/(p+rc)

def chrf(c, r, n=6, beta=2.0):
    c = re.sub(r"\s+", "", unicodedata.normalize("NFC", c)); r = re.sub(r"\s+", "", unicodedata.normalize("NFC", r))
    P=[];R=[]
    for k in range(1, n+1):
        cg = Counter(c[i:i+k] for i in range(len(c)-k+1)); rg = Counter(r[i:i+k] for i in range(len(r)-k+1))
        if not cg or not rg: continue
        ov = sum((cg & rg).values()); P.append(ov/sum(cg.values())); R.append(ov/sum(rg.values()))
    p, rc = sum(P)/len(P), sum(R)/len(R)
    return 0.0 if p+rc==0 else (1+beta**2)*p*rc/(beta**2*p+rc)

def strip_diacritics(s):
    s = unicodedata.normalize("NFD", s); s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return s.replace("đ","d").replace("Đ","D")

# Each case: reference, candidates; segmented forms supply gold word boundaries.
cases = {
 "Vietnamese": dict(
   ref=("Bệnh nhân nên uống thuốc sau bữa ăn.", "bệnh_nhân nên uống thuốc sau bữa_ăn"),
   cands={
    "C1 correct paraphrase": ("Người bệnh cần uống thuốc sau khi ăn.", "người_bệnh cần uống thuốc sau khi ăn"),
    "C2 meaning reversed (before meals)": ("Bệnh nhân nên uống thuốc trước bữa ăn.", "bệnh_nhân nên uống thuốc trước bữa_ăn"),
    "C3 same text, diacritics stripped": (None, None),
   }),
 "Thai": dict(
   ref=("ผู้ป่วยควรกินยาหลังอาหาร", "ผู้ป่วย|ควร|กิน|ยา|หลัง|อาหาร"),
   cands={
    "C1 correct paraphrase": ("คนไข้ควรทานยาหลังมื้ออาหาร", "คนไข้|ควร|ทาน|ยา|หลัง|มื้อ|อาหาร"),
    "C2 meaning reversed (before meals)": ("ผู้ป่วยควรกินยาก่อนอาหาร", "ผู้ป่วย|ควร|กิน|ยา|ก่อน|อาหาร"),
   }),
 "Indonesian": dict(
   ref=("Pasien sebaiknya meminum obat setelah makan.", "pasien baik minum obat telah makan"),
   cands={
    "C1 correct paraphrase": ("Obat diminum pasien sesudah makan.", "obat minum pasien sudah makan"),
    "C2 meaning reversed (before meals)": ("Pasien sebaiknya meminum obat sebelum makan.", "pasien baik minum obat belum makan"),
   }),
}
def main():
    rows=[]
    for lang, d in cases.items():
        rr, rseg = d["ref"]
        for name,(c,cseg) in d["cands"].items():
            if c is None:  # diacritic-stripped copy of the reference
                c = strip_diacritics(rr); cseg = strip_diacritics(rseg)
            row = dict(lang=lang, cand=name, text=c,
              r1_default=rouge1_f(tok_rouge_default(c), tok_rouge_default(rr)),
              r1_ws=rouge1_f(tok_ws(c), tok_ws(rr)),
              r1_rx=rouge1_f(tok_regex(c), tok_regex(rr)),
              r1_seg=rouge1_f(tok_seg(cseg), tok_seg(rseg)),
              chrf=chrf(c, rr),
              ntok_default=len(tok_rouge_default(c)), ntok_ws=len(tok_ws(c)), ntok_rx=len(tok_regex(c)), ntok_seg=len(tok_seg(cseg)))
            rows.append(row)
    if __name__ == "__main__":
      for r in rows:
        print(f"{r['lang']:<10} {r['cand']:<36} R1-default={r['r1_default']:.2f}  R1-ws={r['r1_ws']:.2f}  R1-regex={r['r1_rx']:.2f}  R1-seg/lemma={r['r1_seg']:.2f}  chrF={r['chrf']:.2f}  | tokens(default/ws/regex/seg)={r['ntok_default']}/{r['ntok_ws']}/{r['ntok_rx']}/{r['ntok_seg']}")
    print()
    for lang,d in cases.items():
        print(lang, 'default:', tok_rouge_default(d['ref'][0]), '| regex:', tok_regex(d['ref'][0]))
    # Collision demo: distinct Vietnamese words collapse under the default tokenizer
    pairs=[("bán","bạn"),("sau","sáu"),("thuốc","thước"),("bệnh","bênh")]
    print('\nVietnamese minimal pairs under default tokenizer:', [(a,b,tok_rouge_default(a),tok_rouge_default(b)) for a,b in pairs])
    # Unicode facts
    for s in ["ệ","Bệnh","ำ","น้ำ"]:
        print(repr(s), 'NFC cp=',len(unicodedata.normalize('NFC',s)), 'NFD cp=',len(unicodedata.normalize('NFD',s)), 'NFKC=',[hex(ord(x)) for x in unicodedata.normalize('NFKC',s)], 'utf8 bytes=',len(s.encode()))
    print('NFC==NFD for Bệnh:', unicodedata.normalize('NFC','Bệnh')==unicodedata.normalize('NFD','Bệnh'))
    print('NFKC changes Thai น้ำ:', unicodedata.normalize('NFKC','น้ำ')!='น้ำ')
    for lang,d in cases.items():
        s=d['ref'][0]; print(lang,'chars=',len(s),'utf8 bytes=',len(s.encode()),'bytes/char=%.2f'%(len(s.encode())/len(s)), 'whitespace tokens=',len(s.split()))
    json.dump(rows,open('probe_results.json','w'),ensure_ascii=False,indent=1)

if __name__ == "__main__":
    main()
