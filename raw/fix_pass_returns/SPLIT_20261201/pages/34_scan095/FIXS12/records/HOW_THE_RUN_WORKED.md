# How the run worked: FIXS12_34_095

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS12_34_095

Page: cote 34, scan 95. Written by tools/done.py from out/progress.log, 2026-12-01 15:22:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PLAIN | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:47:39 UTC  PLACES  places=5 pictures=2 his=0 placed_by_map=5
2026-12-01 10:48:15 UTC  CROP  P01 P01_c01.jpg scan_box=188,40,381,115 size=700x272
2026-12-01 10:48:15 UTC  CROP  P01 P01_c02.jpg scan_box=509,36,743,116 size=700x239
2026-12-01 10:48:15 UTC  CROP  P01 P01_c03.jpg scan_box=887,45,1183,116 size=700x168
2026-12-01 10:48:16 UTC  CROP  P01 P01_c04.jpg scan_box=1173,49,1443,136 size=700x226
2026-12-01 10:48:16 UTC  CROP  P03 P03_c01.jpg scan_box=216,216,409,277 size=700x221
2026-12-01 10:48:16 UTC  CROP  P03 P03_c02.jpg scan_box=568,187,791,289 size=700x320
2026-12-01 10:48:16 UTC  CROP  P03 P03_c03.jpg scan_box=869,197,1017,295 size=700x464
2026-12-01 10:48:17 UTC  CROP  P03 P03_c04.jpg scan_box=1017,194,1367,299 size=700x210
2026-12-01 10:48:17 UTC  CROP  P03 P03_c05.jpg scan_box=851,330,984,443 size=700x595
2026-12-01 10:48:17 UTC  CROP  P03 P03_c06.jpg scan_box=1022,327,1212,434 size=700x394
2026-12-01 10:48:17 UTC  CROP  P03 P03_c07.jpg scan_box=1206,328,1498,443 size=700x276
2026-12-01 10:48:18 UTC  CROP  P04 P04_c01.jpg scan_box=699,522,934,609 size=700x259
2026-12-01 10:48:18 UTC  CROP  P04 P04_c02.jpg scan_box=1019,518,1286,627 size=700x286
2026-12-01 10:48:39 UTC  CROP  P05 P05_c01.jpg scan_box=532,677,1012,805 size=700x187 on=page.jpg
2026-12-01 10:48:39 UTC  CROP  P04 P04_c03.jpg scan_box=1108,563,1203,631 size=700x501
2026-12-01 10:48:57 UTC  READINGS  places=5 letters=8 seen_sha256=8eb237549922460c8bf5c341790e67dc876c1af48f3621e26569d7736dead4bb
2026-12-01 10:49:36 UTC  APPLY  places=5 changed=3 page_sha256=ce0340b902b21add8c7931f9cdb057a4e69664647c188acb93f8f4d53f0da15e answers_sha256=a771cf202ab8469a4b5c19309d9614ae22eb362b3041c5d2d918bf6bc3f37d62 unknown_commands=0
2026-12-01 10:49:36 UTC  DONE  all conditions hold
2026-12-01 15:22:02 UTC  DONE  all conditions hold
```
