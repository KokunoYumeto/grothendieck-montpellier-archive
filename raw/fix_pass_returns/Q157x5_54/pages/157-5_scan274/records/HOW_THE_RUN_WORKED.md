# How the run worked: Q157x5_54_157-5_274

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_54_157-5_274

Page: cote 157-5, scan 274. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:17:21 UTC  PLACES  places=9 pictures=2 his=0 placed_by_map=14
2026-12-03 20:17:30 UTC  CROP  P01 P01_c01.jpg scan_box=598,557,1117,702 size=700x196
2026-12-03 20:17:30 UTC  CROP  P02 P02_c01.jpg scan_box=1210,556,1435,649 size=700x289
2026-12-03 20:17:30 UTC  CROP  P03 P03_c01.jpg scan_box=398,693,694,812 size=700x281
2026-12-03 20:17:30 UTC  CROP  P04 P04_c01.jpg scan_box=1229,638,1473,776 size=700x396
2026-12-03 20:17:31 UTC  CROP  P06 P06_c01.jpg scan_box=408,934,704,1055 size=700x286
2026-12-03 20:17:31 UTC  CROP  P07 P07_c01.jpg scan_box=229,1054,439,1174 size=700x400
2026-12-03 20:17:31 UTC  CROP  P10 P10_c01.jpg scan_box=887,1689,1232,1866 size=700x359
2026-12-03 20:17:31 UTC  CROP  P12 P12_c01.jpg scan_box=1052,1872,1455,2034 size=700x281
2026-12-03 20:17:31 UTC  CROP  P13 P13_c01.jpg scan_box=1119,2017,1399,2174 size=700x392
2026-12-03 20:17:31 UTC  CROP  P11 P11_c01.jpg scan_box=1470,1707,1665,1833 size=700x452
2026-12-03 20:17:31 UTC  CROP  P14 P14_c01.jpg scan_box=988,2110,1249,2231 size=700x325
2026-12-03 20:17:47 UTC  READINGS  places=9 letters=9 seen_sha256=46c7b436af24324676579186be065018a597279563a2928b30d5ec72361539bb
2026-12-03 20:17:56 UTC  CROP  X01 X01_c01.jpg scan_box=585,2172,1002,2275 size=700x173 on=G02
2026-12-03 20:17:56 UTC  CROP  P09 P09_c01.jpg scan_box=389,1637,1288,1849 size=700x165
2026-12-03 20:18:33 UTC  APPLY  places=9 changed=5 page_sha256=de0789341dcea35185f7e09d060b59fec0ae8e77538b8893e4e3663dd68c75d2 answers_sha256=98c001bff6ef8c7318f23ad5ca02ca80bc6e55598d49850910fbb078bc8b9132 unknown_commands=0
2026-12-03 20:18:33 UTC  DONE  all conditions hold
2026-12-03 20:18:40 UTC  DONE  all conditions hold
```
