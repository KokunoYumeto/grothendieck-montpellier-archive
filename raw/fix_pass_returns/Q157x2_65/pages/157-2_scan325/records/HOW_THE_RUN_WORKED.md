# How the run worked: Q157x2_65_157-2_325

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_65_157-2_325

Page: cote 157-2, scan 325. Written by tools/done.py from out/progress.log, 2026-12-03 15:48:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:49 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=20
2026-12-03 15:41:57 UTC  CROP  P01 P01_c01.jpg scan_box=246,85,820,195 size=700x134
2026-12-03 15:41:58 UTC  CROP  P03 P03_c01.jpg scan_box=1095,189,1186,262 size=700x562
2026-12-03 15:41:58 UTC  CROP  P05 P05_c01.jpg scan_box=719,375,827,444 size=700x447
2026-12-03 15:41:58 UTC  CROP  P05 P05_c02.jpg scan_box=1389,359,1510,428 size=700x399
2026-12-03 15:41:59 UTC  CROP  P07 P07_c01.jpg scan_box=391,678,877,779 size=700x145
2026-12-03 15:41:59 UTC  CROP  P09 P09_c01.jpg scan_box=520,893,638,984 size=700x540
2026-12-03 15:42:00 UTC  CROP  P10 P10_c01.jpg scan_box=560,1024,838,1150 size=700x317
2026-12-03 15:42:01 UTC  CROP  P10 P10_c02.jpg scan_box=950,1024,1426,1150 size=700x185
2026-12-03 15:42:01 UTC  CROP  P10 P10_c03.jpg scan_box=1477,1043,1672,1158 size=700x413
2026-12-03 15:42:02 UTC  CROP  P11 P11_c01.jpg scan_box=435,1268,616,1367 size=700x383
2026-12-03 15:42:02 UTC  CROP  P15 P15_c01.jpg scan_box=986,1788,1202,1944 size=700x506
2026-12-03 15:42:03 UTC  CROP  P15 P15_c02.jpg scan_box=671,1876,980,1947 size=700x161
2026-12-03 15:42:03 UTC  CROP  P17 P17_c01.jpg scan_box=1096,2096,1270,2171 size=700x302
2026-12-03 15:42:03 UTC  CROP  P21 P21_c01.jpg scan_box=7,1187,602,1435 size=700x292 on=page.jpg
2026-12-03 15:42:04 UTC  CROP  P21 P21_c02.jpg scan_box=19,1419,461,1743 size=700x513
2026-12-03 15:44:27 UTC  READINGS  places=11 letters=11 seen_sha256=1c3298f4d4d3939388442e463fbfee33c92a7103c342f931412f396bb4b837f7
2026-12-03 15:48:25 UTC  APPLY  places=11 changed=8 page_sha256=bbf1047bbcad7bcdece99329a5a275a0306f000d9f0fe4cc44837b27e1c30499 answers_sha256=b4828772fecd427196110d895224757bf44aa9b48a2a29831574ec5c7318000a unknown_commands=0
2026-12-03 15:48:25 UTC  DONE  all conditions hold
```
