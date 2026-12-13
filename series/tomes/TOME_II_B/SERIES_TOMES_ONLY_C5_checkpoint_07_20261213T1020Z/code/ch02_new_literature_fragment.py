#!/usr/bin/env python3
"""Reproduce the records-only bibliography crosswalk from frozen receipts."""
import csv,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
R=ROOT/"records"
KEYS={
 "CH02-PRIMARY-SGA2":("BCE-SGA2","2005 recomposed edition"),
 "CH02-PRIMARY-ACMV-WALKER":("BCE-ACMVWalker2022","2022"),
 "CH02-PRIMARY-SPIESS-SZAMUELY":("BCE-SpiessSzamuely2003","2003"),
 "CH02-PRIMARY-SAITO1992":("BCE-Saito1992","1992"),
 "CH02-PRIMARY-ABV":("BCE-AyoubBarbieriViale2009","2009"),
 "CH02-PRIMARY-OTTEM-SUZUKI":("BCE-OttemSuzuki2020","2020"),
 "CH02-PRIMARY-SUZUKI2020":("BCE-Suzuki2020","2020"),
 "CH02-PRIMARY-SUZUKI2021":("BCE-Suzuki2021","2021"),
 "CH02-PRIMARY-SCHOEN2000":("BCE-Schoen2000","2000"),
 "CH02-PRIMARY-SV1996":("BCE-SuslinVoevodsky1996","1996"),
 "CH02-PRIMARY-DEJONG1996":("BCE-DeJong1996","1996"),
 "CH02-PRIMARY-STACKS-BERTINI":("BCE-Stacks0G4F","2026"),
 "CH02-PRIMARY-STACKS-PROJBUNDLE":("BCE-Stacks02TX","2026"),
 "CH02-PRIMARY-MILNE-WEIL":("BCE-Milne1986","1986"),
 "CH02-PRIMARY-MILNE-QUOTIENT":("BCE-MilneGroups","2015-12-20 v2.00"),
 "CH02-PRIMARY-STACKS-DESCENT":("BCE-Stacks023Q","2026"),
}
src=json.loads((R/"CH02_NEW_PRIMARY_RECEIPTS.json").read_text())["sources"]
rows=[]
for s in src:
 key,date=KEYS[s["id"]]
 rows.append(dict(identifier=key,authors=s["author"],title=s["title"],date=date,where_used="Chapter2; "+s["locators"],how_used=s["application"],url=s["url"],verification="Primary opened at stated scope: "+s["read_scope"]+" Receipt: CH02_NEW_PRIMARY_RECEIPTS.json#"+s["id"]))
for key,tag,description in [
 ("BCE-Stacks0FD6","0FD6","Lemma33.47.3,smooth Bertini"),
 ("BCE-Stacks0FD4","0FD4","Section33.47,Bertini; containing section of Lemma33.47.1"),
 ("BCE-Stacks0FD5","0FD5","Lemma33.47.1,direct tag; prescribed finite-subscheme separation")]:
 rows.append(dict(identifier=key,authors="The Stacks Project Authors",title=description,date="2026",where_used="Chapter2; nonproper curve selection and integral surface sections",how_used="Use with explicit finite-support incidence and smoothness conditions.",url="https://stacks.math.columbia.edu/tag/"+tag,verification="Relevant complete statement/proof read in Section33.47; exact direct lemma tag distinguished from section tag."))
with (R/"CH02_NEW_LITERATURE_PROPOSED.tsv").open("w",newline="") as f:
 w=csv.DictWriter(f,fieldnames=["identifier","authors","title","date","where_used","how_used","url","verification"],delimiter="\t",lineterminator="\n")
 w.writeheader();w.writerows(rows)
print("Wrote",len(rows),"literature rows; master files unchanged.")
