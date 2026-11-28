# Fetch plain-text Wikipedia articles (health, education, religion) for eight Southeast Asian languages.
import json, urllib.parse, time, sys, subprocess
UA = {'User-Agent': 'sea-script-probe/1.0 (academic tokenization study)'}
LANGS = ['id', 'ms', 'tl', 'vi', 'th', 'lo', 'km', 'my']
TOPICS = ['Diabetes', 'Education', 'Religion']
def api(lang, **p):
    p.update(format='json', formatversion='2')
    url = f'https://{lang}.wikipedia.org/w/api.php?' + urllib.parse.urlencode(p)
    for attempt in range(6):
        out = subprocess.run(['curl', '-s', '-m', '60', '-A', UA['User-Agent'], url], capture_output=True, text=True).stdout
        try: return json.loads(out)
        except Exception:
            print('retry', lang, attempt, out[:80].replace('\n',' '), file=sys.stderr); time.sleep(10 * (attempt + 1))
    raise RuntimeError('failed ' + url)
meta = []
for t in TOPICS:
    ll = api('en', action='query', prop='langlinks', titles=t, lllimit='500', redirects='1')
    links = {l['lang']: l['title'] for l in ll['query']['pages'][0].get('langlinks', [])}
    for lang in LANGS:
        title = links.get(lang)
        if not title: meta.append(dict(lang=lang, topic=t, title=None)); continue
        r = api(lang, action='query', prop='extracts|revisions', explaintext='1', rvprop='ids|timestamp', titles=title, redirects='1')
        pg = r['query']['pages'][0]; text = pg.get('extract', '')
        open(f'corpus/{lang}_{t}.txt', 'w', encoding='utf8').write(text)
        meta.append(dict(lang=lang, topic=t, title=pg.get('title'), revid=pg['revisions'][0]['revid'], timestamp=pg['revisions'][0]['timestamp'], chars=len(text)))
        time.sleep(1.5)
json.dump(meta, open('corpus/meta.json', 'w'), ensure_ascii=False, indent=1)
for m in meta: print(m)
