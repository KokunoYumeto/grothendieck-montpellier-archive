# How the run worked: Q7_52_7_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q7_52_7_057

Page: cote 7, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:52 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=13
2026-12-02 11:40:28 UTC  CROP  P02 P02_c01.jpg scan_box=1381,483,1630,572 size=700x250
2026-12-02 11:40:28 UTC  CROP  P05 P05_c01.jpg scan_box=300,860,403,952 size=700x625
2026-12-02 11:40:28 UTC  CROP  P06 P06_c01.jpg scan_box=974,851,1085,913 size=700x391 on=G02
2026-12-02 11:40:28 UTC  CROP  P08 P08_c01.jpg scan_box=794,945,1100,1030 size=700x194
2026-12-02 11:40:28 UTC  CROP  P10 P10_c01.jpg scan_box=699,1496,1366,1611 size=700x121
2026-12-02 11:40:29 UTC  CROP  P11 P11_c01.jpg scan_box=270,1704,443,1783 size=700x320
2026-12-02 11:40:29 UTC  CROP  P17 P17_c01.jpg scan_box=214,68,437,195 size=700x399
2026-12-02 11:40:29 UTC  CROP  P15 P15_c01.jpg scan_box=210,233,318,441 size=363x700
2026-12-02 11:41:15 UTC  READINGS  places=7 letters=14 seen_sha256=e4054e9a4c9c253f61b8555d2fd89ea54c5f45470ef4a5c30907bfe33cea175a
2026-12-02 11:42:00 UTC  CROP  P17 P17_c02.jpg scan_box=1207,26,1522,149 size=700x273
2026-12-02 11:43:30 UTC  APPLY  places=7 changed=2 page_sha256=d0535399f3730188ffce9b1430cce775033bd2d3eee35046faa9ddfab4059f1b answers_sha256=5c4478b0cfc51ac798c54013a789651a2eb6ef8f3a82a7dad8d7b07c996080e8 unknown_commands=0
2026-12-02 11:43:31 UTC  DONE  all conditions hold
2026-12-02 12:17:12 UTC  DONE  all conditions hold
```
