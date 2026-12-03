# How the run worked: Q157x5_72_157-5_361

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_72_157-5_361

Page: cote 157-5, scan 361. Written by tools/done.py from out/progress.log, 2026-12-03 18:19:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:15:13 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=15
2026-12-03 18:15:50 UTC  CROP  P01 P01_c01.jpg scan_box=750,349,856,394 size=700x297
2026-12-03 18:15:50 UTC  CROP  P01 P01_c02.jpg scan_box=961,345,1044,415 size=700x590
2026-12-03 18:15:50 UTC  CROP  P03 P03_c01.jpg scan_box=401,703,615,820 size=700x383
2026-12-03 18:15:50 UTC  CROP  P04 P04_c01.jpg scan_box=216,915,512,1047 size=700x312
2026-12-03 18:15:51 UTC  CROP  P07 P07_c01.jpg scan_box=969,973,1395,1069 size=700x158
2026-12-03 18:15:51 UTC  CROP  P08 P08_c01.jpg scan_box=236,1198,380,1293 size=700x462
2026-12-03 18:15:51 UTC  CROP  P09 P09_c01.jpg scan_box=412,1174,603,1274 size=700x366
2026-12-03 18:15:51 UTC  CROP  P12 P12_c01.jpg scan_box=408,1412,526,1497 size=700x504
2026-12-03 18:15:51 UTC  CROP  P15 P15_c01.jpg scan_box=1172,2156,1429,2249 size=700x253
2026-12-03 18:15:51 UTC  CROP  P14 P14_c01.jpg scan_box=345,1768,621,1862 size=700x238 on=G04
2026-12-03 18:17:02 UTC  READINGS  places=8 letters=8 seen_sha256=f3abb126a9fd0c979a59f77eba53648a21525ce1a6b2bfaf4e24b055a901e2f5
2026-12-03 18:18:39 UTC  CROP  X01 X01_c01.jpg scan_box=562,1887,710,1987 size=700x473 on=G04
2026-12-03 18:18:40 UTC  CROP  X02 X02_c01.jpg scan_box=249,1561,391,1656 size=700x468 on=G04
2026-12-03 18:19:14 UTC  APPLY  places=8 changed=8 page_sha256=e1ec8ac261722e4100b7a5b9d408d8ed227398747d00ae70b4811c857e82ed91 answers_sha256=5588df318bb762ec1f3e7a71c0836fd6e94826e4eacf614000174071ad754fa9 unknown_commands=0
2026-12-03 18:19:14 UTC  DONE  all conditions hold
```
