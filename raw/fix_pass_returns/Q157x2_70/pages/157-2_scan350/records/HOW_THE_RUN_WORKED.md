# How the run worked: Q157x2_70_157-2_350

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_70_157-2_350

Page: cote 157-2, scan 350. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:53 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=15
2026-12-03 15:25:40 UTC  CROP  P03 P03_c01.jpg scan_box=699,527,945,625 size=700x279
2026-12-03 15:25:41 UTC  CROP  P04 P04_c01.jpg scan_box=1312,555,1539,624 size=700x213
2026-12-03 15:25:41 UTC  CROP  P06 P06_c01.jpg scan_box=1048,636,1170,705 size=700x396
2026-12-03 15:25:41 UTC  CROP  P08 P08_c01.jpg scan_box=674,733,809,799 size=700x342
2026-12-03 15:25:41 UTC  CROP  P09 P09_c01.jpg scan_box=1364,710,1472,780 size=700x454
2026-12-03 15:25:42 UTC  CROP  P10 P10_c01.jpg scan_box=593,806,910,905 size=700x219
2026-12-03 15:25:42 UTC  CROP  P12 P12_c01.jpg scan_box=253,897,519,992 size=700x250
2026-12-03 15:25:44 UTC  CROP  P13 P13_c01.jpg scan_box=479,1269,1142,1372 size=700x109
2026-12-03 15:25:44 UTC  CROP  P14 P14_c01.jpg scan_box=605,1611,1164,1710 size=700x124
2026-12-03 15:25:45 UTC  CROP  P15 P15_c01.jpg scan_box=891,2180,1416,2262 size=700x109
2026-12-03 15:26:29 UTC  CROP  P13 P13_c02.jpg scan_box=1152,1031,1664,1146 size=700x157 on=G03
2026-12-03 15:26:29 UTC  CROP  P15 P15_c02.jpg scan_box=1347,1696,1546,1759 size=700x222
2026-12-03 15:27:11 UTC  READINGS  places=10 letters=10 seen_sha256=201876903888a118145a9deac39d49e14b88a903a00077e9192c610732d07807
2026-12-03 15:29:54 UTC  APPLY  places=10 changed=4 page_sha256=c5a336675e0eaac7d3b385fc290b635926731660e91c178f89f7bdbf934e3136 answers_sha256=31ce3744d324ae5926731481ecbed11850be3972b2402d8a9569e82aa9fcb861 unknown_commands=0
2026-12-03 15:29:54 UTC  DONE  all conditions hold
```
