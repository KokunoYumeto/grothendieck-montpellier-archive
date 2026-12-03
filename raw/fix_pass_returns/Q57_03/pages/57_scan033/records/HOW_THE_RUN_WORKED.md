# How the run worked: Q57_03_57_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_03_57_033

Page: cote 57, scan 33. Written by tools/done.py from out/progress.log, 2026-12-03 14:49:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:30:06 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=22
2026-12-03 14:32:26 UTC  CROP  P01 P01_c01.jpg scan_box=572,25,1159,116 size=700x109
2026-12-03 14:32:26 UTC  CROP  P02 P02_c01.jpg scan_box=612,93,680,166 size=652x700
2026-12-03 14:32:26 UTC  CROP  P03 P03_c01.jpg scan_box=1333,105,1560,178 size=700x225
2026-12-03 14:32:26 UTC  CROP  P05 P05_c01.jpg scan_box=1210,325,1377,387 size=700x260
2026-12-03 14:32:27 UTC  CROP  P06 P06_c01.jpg scan_box=664,442,776,500 size=700x362
2026-12-03 14:32:27 UTC  CROP  P07 P07_c01.jpg scan_box=1085,424,1228,485 size=700x299
2026-12-03 14:32:27 UTC  CROP  P08 P08_c01.jpg scan_box=454,558,510,637 size=496x700
2026-12-03 14:32:27 UTC  CROP  P09 P09_c01.jpg scan_box=799,555,978,620 size=700x254
2026-12-03 14:32:27 UTC  CROP  P10 P10_c01.jpg scan_box=1444,589,1508,654 size=689x700
2026-12-03 14:32:27 UTC  CROP  P11 P11_c01.jpg scan_box=1217,620,1624,687 size=700x115
2026-12-03 14:32:28 UTC  CROP  P12 P12_c01.jpg scan_box=645,679,783,737 size=700x294
2026-12-03 14:32:28 UTC  CROP  P13 P13_c01.jpg scan_box=577,727,1035,834 size=700x164
2026-12-03 14:32:28 UTC  CROP  P13 P13_c02.jpg scan_box=1260,733,1494,810 size=700x230
2026-12-03 14:32:28 UTC  CROP  P14 P14_c01.jpg scan_box=927,794,1238,893 size=700x223
2026-12-03 14:32:28 UTC  CROP  P15 P15_c01.jpg scan_box=983,872,1267,946 size=700x182
2026-12-03 14:32:28 UTC  CROP  P16 P16_c01.jpg scan_box=1209,928,1342,1016 size=700x463
2026-12-03 14:32:29 UTC  CROP  P17 P17_c01.jpg scan_box=315,1051,616,1127 size=700x177
2026-12-03 14:32:29 UTC  CROP  P18 P18_c01.jpg scan_box=460,1168,681,1265 size=700x307
2026-12-03 14:32:29 UTC  CROP  P18 P18_c02.jpg scan_box=885,1129,1431,1234 size=700x135
2026-12-03 14:32:29 UTC  CROP  P19 P19_c01.jpg scan_box=386,1267,779,1358 size=700x162
2026-12-03 14:32:29 UTC  CROP  P20 P20_c01.jpg scan_box=541,1361,769,1438 size=700x236
2026-12-03 14:32:29 UTC  CROP  P21 P21_c01.jpg scan_box=734,1427,1220,1567 size=700x202
2026-12-03 14:32:30 UTC  CROP  P22 P22_c01.jpg scan_box=819,1970,993,2048 size=700x314
2026-12-03 14:34:28 UTC  READINGS  places=21 letters=42 seen_sha256=bd570938b8add90287878b4d2cd631fef6055421f117e19583297df1ed2009c7
2026-12-03 14:36:21 UTC  CROP  X01 X01_c01.jpg scan_box=1059,326,1383,388 size=700x134 on=G02
2026-12-03 14:38:27 UTC  APPLY  places=21 changed=10 page_sha256=02dcb9b653a85b37e31bb9989663aaa348d5250193ae3c5903be8f204d365476 answers_sha256=da2a5f898f91fe36e38529062527b4b1ebad6ed126f511fc35699254cf274f83 unknown_commands=0
2026-12-03 14:38:27 UTC  DONE  all conditions hold
2026-12-03 14:42:47 UTC  DONE  all conditions hold
2026-12-03 14:49:51 UTC  DONE  all conditions hold
```
