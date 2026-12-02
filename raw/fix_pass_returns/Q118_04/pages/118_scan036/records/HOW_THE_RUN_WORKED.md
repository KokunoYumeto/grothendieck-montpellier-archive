# How the run worked: Q118_04_118_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_04_118_036

Page: cote 118, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 19:36:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:30:24 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=31
2026-12-02 19:31:28 UTC  CROP  P02 P02_c01.jpg scan_box=293,192,467,285 size=700x374
2026-12-02 19:31:29 UTC  CROP  P03 P03_c01.jpg scan_box=970,192,1072,275 size=700x570
2026-12-02 19:31:30 UTC  CROP  P04 P04_c01.jpg scan_box=1303,293,1441,350 size=700x289
2026-12-02 19:31:30 UTC  CROP  P06 P06_c01.jpg scan_box=697,391,909,502 size=700x367
2026-12-02 19:31:32 UTC  CROP  P07 P07_c01.jpg scan_box=1179,463,1403,560 size=700x303
2026-12-02 19:31:33 UTC  CROP  P08 P08_c01.jpg scan_box=303,879,462,962 size=700x365
2026-12-02 19:31:35 UTC  CROP  P09 P09_c01.jpg scan_box=732,814,862,905 size=700x490
2026-12-02 19:31:35 UTC  CROP  P10 P10_c01.jpg scan_box=1141,783,1299,866 size=700x368
2026-12-02 19:31:36 UTC  CROP  P12 P12_c01.jpg scan_box=327,995,468,1096 size=700x501
2026-12-02 19:31:37 UTC  CROP  P13 P13_c01.jpg scan_box=1009,953,1148,1022 size=700x347
2026-12-02 19:31:38 UTC  CROP  P15 P15_c01.jpg scan_box=648,1075,751,1158 size=700x564
2026-12-02 19:31:38 UTC  CROP  P16 P16_c01.jpg scan_box=847,1069,983,1163 size=700x484
2026-12-02 19:31:39 UTC  CROP  P17 P17_c01.jpg scan_box=493,1200,715,1287 size=700x274
2026-12-02 19:31:40 UTC  CROP  P20 P20_c01.jpg scan_box=321,1469,435,1564 size=700x583
2026-12-02 19:31:41 UTC  CROP  P21 P21_c01.jpg scan_box=1258,1387,1702,1546 size=700x251
2026-12-02 19:31:41 UTC  CROP  P22 P22_c01.jpg scan_box=688,1610,1176,1730 size=700x172
2026-12-02 19:31:43 UTC  CROP  P23 P23_c01.jpg scan_box=277,1793,576,1875 size=700x192
2026-12-02 19:31:44 UTC  CROP  P26 P26_c01.jpg scan_box=1202,1957,1584,2081 size=700x227
2026-12-02 19:31:45 UTC  CROP  P29 P29_c01.jpg scan_box=979,2038,1232,2122 size=700x232
2026-12-02 19:32:50 UTC  READINGS  places=20 letters=40 seen_sha256=11cc1c4cfccc13f7776c9aac11f666f90364c3397a8e35a17aed465f69276a5f
2026-12-02 19:34:07 UTC  CROP  P26 P26_c02.jpg scan_box=1253,1976,1468,2092 size=700x378
2026-12-02 19:34:07 UTC  CROP  P12 P12_c02.jpg scan_box=1578,771,1734,903 size=700x592
2026-12-02 19:35:17 UTC  CROP  X01 X01_c01.jpg scan_box=266,1558,587,1670 size=700x244 on=G04
2026-12-02 19:36:21 UTC  APPLY  places=20 changed=7 page_sha256=6ccb714e6f2569258f746fdbc354397fee3c14e314da3eeaa8f0da43a655e2dd answers_sha256=6caec2438fdd690cf7d7b84613522551e330164d55732fccda842a38045aef7e unknown_commands=0
2026-12-02 19:36:21 UTC  DONE  all conditions hold
```
