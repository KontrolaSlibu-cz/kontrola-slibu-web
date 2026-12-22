#!/usr/bin/env python3
"""Read official PSP Czech Chamber voting ZIPs and emit one verified roll call.
The JSON is printed to CI logs for manual review and explicit publication.
"""
import json
import io
import re
import sys
import zipfile
import urllib.request
from datetime import datetime
from collections import Counter
from pathlib import Path

ID = "88876"
DATE = datetime(2026, 10, 24)
BASE = "https://www.psp.cz/eknih/cdrom/opendata/"
def fetch(zipname):
    failures=[]
    for base in (BASE, "https://public.psp.cz/eknih/cdrom/opendata/"):
        try:
            req=urllib.request.Request(base+zipname,headers={"User-Agent":"AbySeNezapomnelo/1.0 (public research)"})
            with urllib.request.urlopen(req,timeout=40) as r:
                body=r.read()
            z=zipfile.ZipFile(io.BytesIO(body))
            print("Downloaded", zipname, "bytes", len(body), "files",z.namelist(),flush=True)
            return z
        except Exception as exc:
            failures.append(str(exc))
    raise RuntimeError(zipname+": "+"; ".join(failures))

def rows(z,prefix):
    matched=[s for s in z.namelist() if s.lower().split("/")[-1].startswith(prefix.lower()) and s.lower().endswith(".unl")]
    if not matched: raise ValueError(f"{prefix} absent in {z.namelist()}")
    for path in matched:
        raw=z.read(path).decode("cp1250")
        for line in raw.splitlines():
            if line:
                v=line.rstrip("|").split("|")
                yield v

def dt(s):
    if not s: return None
    for fmt in ("%d.%m.%Y","%Y-%m-%d","%d.%m.%Y %H:%M:%S"):
        try:return datetime.strptime(s.strip(),fmt)
        except ValueError:pass
    return None

def main():
    votes=fetch("hl-2025ps.zip")
    people=fetch("poslanci.zip")
    summary=[v for v in rows(votes,"hl2025s.unl") if v[0]==ID]
    if len(summary)!=1: raise ValueError(f"Vote summary missing/duplicate: {len(summary)}")
    s=summary[0]
    print("Official summary",s,flush=True)
    rawvotes=[]
    for v in rows(votes,"hl2025h"):
        if len(v)>2 and v[1]==ID: rawvotes.append(v)
    print("Matched individual votes",len(rawvotes),Counter(v[2] for v in rawvotes),flush=True)
    if len(rawvotes)!=200: raise ValueError("Expected 200 official individual rows, got "+str(len(rawvotes)))
    people_map={v[0]:v for v in rows(people,"osoby.unl")}
    mp_map={v[0]:v for v in rows(people,"poslanec.unl")}
    organs={v[0]:v for v in rows(people,"organy.unl")}
    groups={}
    for v in rows(people,"zarazeni.unl"):
        if len(v)<5 or v[2]!="0" or v[1] not in organs: continue
        org=organs[v[1]]
        if len(org)<5 or org[2]!="1":continue
        start,end=dt(v[3]),dt(v[4])
        if start and DATE<start:continue
        if end and DATE>end:continue
        groups.setdefault(v[0],[]).append(org[3] or org[4])
    supplements=json.loads(Path("data/psp_clubs_2026-10-24.json").read_text(encoding="utf-8"))["entries"]
    label={
       "A":"A", "B":"N","N":"N", "C":"Z","K":"Z","F":"0","@":"P", "M":"M",
       "W":"W"
    }
    out=[]
    for id_mp,id_vote,code,*extra in rawvotes:
        if id_mp not in mp_map:raise ValueError("Unknown MP "+id_mp)
        record=mp_map[id_mp]
        pid=record[1]
        if pid not in people_map:raise ValueError("Unknown person "+pid)
        person=people_map[pid]
        first,last=person[3].strip(),person[2].strip()
        club=sorted(set(groups.get(pid,[])))
        method="dated_PSP_membership"
        if len(club)!=1:
            extra=supplements.get(pid)
            if not extra or extra["name"]!=first+" "+last:
                raise ValueError(f"No unique dated club for {first} {last} ({pid}) groups={club} or fallback")
            club=[extra["party"]]
            method=extra["method"]
        out.append({"name":first+" "+last,"vote":label.get(code, "?"),"party":club[0],"psp_person_id":int(pid),"club_method":method})
    out.sort(key=lambda x:(x["party"],x["name"]))
    counts=Counter(x["vote"] for x in out)
    print("VALIDATION counts",dict(counts),"names",len({x["name"] for x in out}),flush=True)
    if counts["A"]!=81 or counts["N"]!=96 or len({x["name"] for x in out})!=200 or "?" in counts:
        raise ValueError("Official votes cannot be verified against expected sums.")
    if len(out)!=200:raise ValueError("Not 200.")
    print("ROLLCALL_JSON="+json.dumps({"source":"PSP official UNL hl-2025ps.zip + poslanci.zip","psp_id":88876,"people":out,"counts":dict(counts)},ensure_ascii=False,separators=(",",":")),flush=True)

if __name__=="__main__":
    main()
