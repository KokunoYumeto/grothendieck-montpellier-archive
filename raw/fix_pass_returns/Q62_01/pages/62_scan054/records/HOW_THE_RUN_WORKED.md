# How the run worked: Q62_01_62_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_01_62_054

Page: cote 62, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 12:16:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:32:42 UTC  PLACES  places=17 pictures=2 his=0 placed_by_map=18
2026-12-02 11:34:04 UTC  CROP  P01 P01_c01.jpg scan_box=411,174,774,277 size=700x199
2026-12-02 11:34:05 UTC  CROP  P02 P02_c01.jpg scan_box=1276,190,1669,302 size=700x199
2026-12-02 11:34:05 UTC  CROP  P03 P03_c01.jpg scan_box=489,305,789,406 size=700x236
2026-12-02 11:34:05 UTC  CROP  P04 P04_c01.jpg scan_box=730,268,955,390 size=700x380
2026-12-02 11:34:05 UTC  CROP  P06 P06_c01.jpg scan_box=680,429,1188,527 size=700x135
2026-12-02 11:34:05 UTC  CROP  P07 P07_c01.jpg scan_box=1474,410,1566,511 size=638x700
2026-12-02 11:34:05 UTC  CROP  P08 P08_c01.jpg scan_box=1560,420,1637,508 size=612x700
2026-12-02 11:34:06 UTC  CROP  P09 P09_c01.jpg scan_box=270,586,404,671 size=700x444
2026-12-02 11:34:06 UTC  CROP  P10 P10_c01.jpg scan_box=410,591,465,663 size=535x700
2026-12-02 11:34:06 UTC  CROP  P12 P12_c01.jpg scan_box=1226,486,1668,662 size=700x279
2026-12-02 11:34:06 UTC  CROP  P14 P14_c01.jpg scan_box=420,680,881,779 size=700x150
2026-12-02 11:34:06 UTC  CROP  P15 P15_c01.jpg scan_box=279,799,504,908 size=700x339
2026-12-02 11:34:06 UTC  CROP  P16 P16_c01.jpg scan_box=1355,782,1608,880 size=700x271
2026-12-02 11:34:07 UTC  CROP  P17 P17_c01.jpg scan_box=389,901,610,975 size=700x234
2026-12-02 11:34:07 UTC  CROP  P18 P18_c01.jpg scan_box=282,1027,1003,1143 size=700x113
2026-12-02 11:34:07 UTC  CROP  P19 P19_c01.jpg scan_box=15,823,278,1334 size=360x700 on=page.jpg
2026-12-02 11:35:34 UTC  CROP  P20 P20_c01.jpg scan_box=41,2032,183,2135 size=700x508 on=page.jpg
2026-12-02 11:36:11 UTC  READINGS  places=17 letters=32 seen_sha256=9549ecf638a67842c19b71ea33e92e0b42d8864cab2dd45e4187f3fd7a51611f
2026-12-02 11:38:32 UTC  CROP  P19 P19_c02.jpg scan_box=167,827,259,911 size=700x639 on=page.jpg
2026-12-02 11:39:43 UTC  APPLY  places=17 changed=11 page_sha256=e67b0ff9382e5f6e7ed850815a25abdc7c3bbb7cc576fe4a523406874fd3601a answers_sha256=43b7d393be402770190691fc54334b4fa47a084b76e598c88e1cda13f1108f94 unknown_commands=0
2026-12-02 11:39:43 UTC  DONE  all conditions hold
2026-12-02 12:16:22 UTC  DONE  all conditions hold
```
