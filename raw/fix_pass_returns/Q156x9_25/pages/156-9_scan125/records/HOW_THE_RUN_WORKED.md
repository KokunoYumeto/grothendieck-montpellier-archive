# How the run worked: Q156x9_25_156-9_125

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_25_156-9_125

Page: cote 156-9, scan 125. Written by tools/done.py from out/progress.log, 2026-12-03 14:46:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: X04 (none (G04 x0.84)).

## The log

```
2026-12-03 14:12:33 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=15
2026-12-03 14:13:46 UTC  CROP  P01 P01_c01.jpg scan_box=1081,132,1203,196 size=700x367
2026-12-03 14:13:46 UTC  CROP  P02 P02_c01.jpg scan_box=922,485,1035,554 size=700x427
2026-12-03 14:13:46 UTC  CROP  P03 P03_c01.jpg scan_box=262,616,582,724 size=700x236
2026-12-03 14:13:47 UTC  CROP  P04 P04_c01.jpg scan_box=909,579,992,690 size=523x700
2026-12-03 14:13:47 UTC  CROP  P04 P04_c02.jpg scan_box=1051,587,1233,687 size=700x385
2026-12-03 14:13:47 UTC  CROP  P05 P05_c01.jpg scan_box=564,886,714,957 size=700x331
2026-12-03 14:13:47 UTC  CROP  P06 P06_c01.jpg scan_box=718,1172,1047,1304 size=700x281
2026-12-03 14:13:47 UTC  CROP  P07 P07_c01.jpg scan_box=1152,1156,1370,1256 size=700x321
2026-12-03 14:13:47 UTC  CROP  P08 P08_c01.jpg scan_box=816,1316,930,1395 size=700x485
2026-12-03 14:13:48 UTC  CROP  P09 P09_c01.jpg scan_box=462,1476,553,1539 size=700x485
2026-12-03 14:13:48 UTC  CROP  P10 P10_c01.jpg scan_box=720,1915,1195,2012 size=700x143
2026-12-03 14:13:48 UTC  CROP  P11 P11_c01.jpg scan_box=903,2011,1165,2129 size=700x315
2026-12-03 14:13:48 UTC  CROP  P12 P12_c01.jpg scan_box=258,2178,436,2248 size=700x275
2026-12-03 14:13:48 UTC  CROP  P13 P13_c01.jpg scan_box=1196,2073,1363,2182 size=700x457
2026-12-03 14:13:48 UTC  CROP  P15 P15_c01.jpg scan_box=1446,2180,1645,2308 size=700x450
2026-12-03 14:15:04 UTC  READINGS  places=14 letters=23 seen_sha256=3243ae45bb045b741fc885c0f9dc65481a41c467ff7ee80f0519d7181d674cb8
2026-12-03 14:17:27 UTC  CROP  X01 X01_c01.jpg scan_box=896,1414,1152,1494 size=700x219 on=G03
2026-12-03 14:17:28 UTC  CROP  X02 X02_c01.jpg scan_box=1088,458,1246,548 size=700x399 on=G02
2026-12-03 14:18:27 UTC  CROP  X03 X03_c01.jpg scan_box=1213,1404,1356,1474 size=700x343 on=G03
2026-12-03 14:19:28 UTC  APPLY  places=14 changed=10 page_sha256=20d8903531fff6e815a3148bad80251a39d5f2b07fdb5e3421bb323dabf04c4f answers_sha256=d1d06efb25fb4f24e102b0c8ad6f32e3ab80dd50d10bcb147674f642dc18c3bd unknown_commands=0
2026-12-03 14:19:28 UTC  DONE  all conditions hold
2026-12-03 14:24:59 UTC  APPLY  places=14 changed=12 page_sha256=8485d72924742f3f418022bd04680761c3588722ba82f16ec3e722dfe9ea8703 answers_sha256=6f382e8eef9e5657b5033c260f8cac542fdd7da58b9abd2b2261f37a9d31d821 unknown_commands=0
2026-12-03 14:24:59 UTC  DONE  all conditions hold
2026-12-03 14:46:47 UTC  APPLY  places=14 changed=12 page_sha256=1e06fe043e1992a38e51d1a0474eb3bfef03c08436778472f420b74dbe4b5630 answers_sha256=dbcca5c777d74bb9874d16a1da16c29b400d735323d223556ed9d807388b57db unknown_commands=0
2026-12-03 14:46:47 UTC  DONE  all conditions hold
```
