#!/usr/bin/env python3
"""Change detection only. NEVER modifies the article database or infers legal status."""
import hashlib, html, json, os, pathlib, re, sys, urllib.request, urllib.error, datetime
from html.parser import HTMLParser

ROOT=pathlib.Path(__file__).resolve().parents[1]
UTC=datetime.timezone.utc
class Strip(HTMLParser):
 def __init__(self):super().__init__();self.text=[];self.ignore=0
 def handle_starttag(self,t,attrs):
  if t in ('script','style','nav','footer'):self.ignore+=1
 def handle_endtag(self,t):
  if t in ('script','style','nav','footer'):self.ignore=max(0,self.ignore-1)
 def handle_data(self,s):
  if not self.ignore:self.text.append(s)

def normalize(raw,ctype):
 if 'html' in ctype:
  h=Strip();h.feed(raw.decode('utf-8','replace'))
  content=' '.join(h.text)
 else:content=raw.decode('utf-8','replace')
 content=html.unescape(content)
 content=re.sub(r'\s+',' ',content)
 # We detect changes to most body text, but a change is not necessarily substantive.
 return content.strip()

def fetch(url):
 req=urllib.request.Request(url,headers={'User-Agent':'KontrolaSlibu-public-source-monitor/1.0 (manual-editorial-review)','Accept':'text/html,text/plain'})
 with urllib.request.urlopen(req, timeout=22) as resp:
  if resp.status!=200:raise RuntimeError('HTTP '+str(resp.status))
  ctype=resp.headers.get('Content-Type','')
  raw=resp.read(1_500_000)
  return normalize(raw,ctype)

def main():
 src=json.loads((ROOT/'data/watch_sources.json').read_text())['sources']
 sp=ROOT/'monitor_state.json';before=json.loads(sp.read_text()) if sp.exists() else {}
 today=datetime.datetime.now(UTC).strftime('%Y-%m-%dT%H:%M:%SZ')
 after=dict(before);changes=[];errors=[];new=0
 for r in src:
  key=r['id']
  try:
   content=fetch(r['url'])
   if len(content)<250:raise ValueError('Stránka nemá dostatek čitelného obsahu')
   digest=hashlib.sha256(content.encode()).hexdigest()
   old=before.get(key)
   if old and old.get('digest')!=digest:changes.append(r)
   if not old:new+=1
   after[key]={'digest':digest,'url':r['url'],'label':r['label'],'checked_at':today,'changed_at':today if old and old.get('digest')!=digest else (old or {}).get('changed_at')}
  except Exception as e:
   errors.append(f"{key}: {type(e).__name__}: {e}")
   # Never mark failed network checks as changes or rewrite previous fingerprint.
 status={'last_checked':today,'mode':'zdrojovy_monitor','sources':len(src),'checked_ok':len(src)-len(errors),'coverage_complete':len(errors)==0,'changed':len(changes),'initial_baselines':new,'errors':errors,'note':'Detekce změny stránky není ověření faktu ani automatická aktualizace článku.'}
 sp.write_text(json.dumps(after,ensure_ascii=False,indent=2)+'\n')
 (ROOT/'data/check_status.json').write_text(json.dumps(status,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps({'changes':changes,'errors':errors,'status':status},ensure_ascii=False))
 if errors and len(errors)==len(src):return 1
 return 0
if __name__=='__main__':sys.exit(main())
