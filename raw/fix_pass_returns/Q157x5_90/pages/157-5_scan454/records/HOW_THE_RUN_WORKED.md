# How the run worked: Q157x5_90_157-5_454

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_90_157-5_454

Page: cote 157-5, scan 454. Written by tools/done.py from out/progress.log, 2026-12-03 15:54:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:04 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=30
2026-12-03 15:41:09 UTC  CROP  P01 P01_c01.jpg scan_box=339,166,844,272 size=700x147
2026-12-03 15:41:10 UTC  CROP  P03 P03_c01.jpg scan_box=693,209,1087,324 size=700x204
2026-12-03 15:41:10 UTC  CROP  P05 P05_c01.jpg scan_box=1025,404,1235,497 size=700x310
2026-12-03 15:41:10 UTC  CROP  P10 P10_c01.jpg scan_box=1398,626,1571,708 size=700x332
2026-12-03 15:41:11 UTC  CROP  P14 P14_c01.jpg scan_box=878,1032,1045,1210 size=657x700
2026-12-03 15:41:11 UTC  CROP  P14 P14_c02.jpg scan_box=1045,1043,1322,1196 size=700x387
2026-12-03 15:41:11 UTC  CROP  P17 P17_c01.jpg scan_box=298,1364,655,1505 size=700x276
2026-12-03 15:41:12 UTC  CROP  P18 P18_c01.jpg scan_box=1081,1286,1383,1400 size=700x264
2026-12-03 15:41:12 UTC  CROP  P19 P19_c01.jpg scan_box=291,1384,966,1523 size=700x144 on=G03
2026-12-03 15:41:12 UTC  CROP  P20 P20_c01.jpg scan_box=1345,1511,1571,1605 size=700x291
2026-12-03 15:41:13 UTC  CROP  P21 P21_c01.jpg scan_box=275,1875,724,1992 size=700x182
2026-12-03 15:41:13 UTC  CROP  P23 P23_c01.jpg scan_box=761,1887,909,2042 size=668x700
2026-12-03 15:41:13 UTC  CROP  P25 P25_c01.jpg scan_box=714,2030,1324,2149 size=700x137
2026-12-03 15:41:14 UTC  CROP  P26 P26_c01.jpg scan_box=270,2192,381,2286 size=700x593
2026-12-03 15:41:14 UTC  CROP  P28 P28_c01.jpg scan_box=286,2255,941,2348 size=700x99
2026-12-03 15:41:14 UTC  CROP  P29 P29_c01.jpg scan_box=1074,2250,1183,2344 size=700x604
2026-12-03 15:43:14 UTC  READINGS  places=15 letters=15 seen_sha256=d11e53ec82ff023dd2a4de81ba2b56aeee035b8dd37f59af1d2b7fde8bb6cd57
2026-12-03 15:45:25 UTC  CROP  P27 P27_c01.jpg scan_box=934,2180,1109,2265 size=700x340
2026-12-03 15:45:25 UTC  CROP  P06 P06_c01.jpg scan_box=241,527,752,681 size=700x211
2026-12-03 15:45:25 UTC  CROP  P12 P12_c01.jpg scan_box=694,961,829,1088 size=700x659
2026-12-03 15:45:26 UTC  CROP  X01 X01_c01.jpg scan_box=1280,2242,1431,2333 size=700x422 on=G03
2026-12-03 15:47:11 UTC  CROP  P08 P08_c01.jpg scan_box=843,471,1217,633 size=700x303
2026-12-03 15:48:33 UTC  CROP  X02 X02_c01.jpg scan_box=833,493,1124,649 size=700x375 on=G01
2026-12-03 15:49:57 UTC  APPLY  places=15 changed=12 page_sha256=958789d11ee415c60c5f09a5665e19f7169bbe0583255f4e1fe962dcfa7b3924 answers_sha256=90538d626c58a024d44384fca8854f243109ca04ee0da57cb9abaa116c5759a8 unknown_commands=0
2026-12-03 15:49:58 UTC  DONE  all conditions hold
2026-12-03 15:54:47 UTC  DONE  all conditions hold
```
