# How the run worked: N34_06_34_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_06_34_072

Page: cote 34, scan 72. Written by tools/done.py from out/progress.log, 2026-12-01 18:11:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |

| decided by | places |
|---|---|
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:48:33 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=5
2026-12-01 17:49:01 UTC  CROP  P03 P03_c01.jpg scan_box=838,152,976,244 size=700x467 on=page.jpg
2026-12-01 17:49:01 UTC  CROP  P05 P05_c01.jpg scan_box=583,247,705,343 size=700x551 on=page.jpg
2026-12-01 17:49:03 UTC  CROP  P06 P06_c01.jpg scan_box=861,236,1201,339 size=700x212 on=page.jpg
2026-12-01 17:49:04 UTC  CROP  P08 P08_c01.jpg scan_box=987,331,1102,423 size=700x560 on=page.jpg
2026-12-01 17:49:04 UTC  CROP  P20 P20_c01.jpg scan_box=392,1104,884,1227 size=700x175 on=page.jpg
2026-12-01 17:49:18 UTC  CROP  P20 P20_c02.jpg scan_box=404,1127,496,1223 size=671x700 on=page.jpg
2026-12-01 17:49:19 UTC  CROP  P20 P20_c03.jpg scan_box=602,1124,820,1227 size=700x331 on=page.jpg
2026-12-01 17:49:35 UTC  READINGS  places=4 letters=7 seen_sha256=5d2e44a58fe48ac341721038cf59c192144a867724e454346571330dd52d6003
2026-12-01 17:50:05 UTC  APPLY  places=4 changed=3 page_sha256=773186ec1e368bed63bff2e11a62512560c931632f96f18e87b038c7008f4042 answers_sha256=39cbf095ce8af4bab2ea62cb85fe1fff5c2a2c1809b5cbfa31d12bb8b630d362 unknown_commands=0
2026-12-01 17:50:05 UTC  DONE  all conditions hold
2026-12-01 18:11:17 UTC  DONE  all conditions hold
```
