# How the run worked: Q56_01_56_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_01_56_022

Page: cote 56, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 10:19:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 10:07:18 UTC  PLACES  places=18 pictures=3 his=0 placed_by_map=24
2026-12-02 10:09:10 UTC  CROP  P01 P01_c01.jpg scan_box=176,48,261,137 size=669x700
2026-12-02 10:09:10 UTC  CROP  P03 P03_c01.jpg scan_box=387,151,968,266 size=700x139
2026-12-02 10:09:10 UTC  CROP  P03 P03_c02.jpg scan_box=955,160,1584,272 size=700x125
2026-12-02 10:09:10 UTC  CROP  P06 P06_c01.jpg scan_box=139,582,249,692 size=700x700
2026-12-02 10:09:10 UTC  CROP  P09 P09_c01.jpg scan_box=1332,661,1561,756 size=700x290
2026-12-02 10:09:11 UTC  CROP  P09 P09_c02.jpg scan_box=617,770,1127,851 size=700x111 on=G02
2026-12-02 10:09:11 UTC  CROP  P10 P10_c01.jpg scan_box=266,858,519,939 size=700x224 on=G02
2026-12-02 10:09:11 UTC  CROP  P10 P10_c02.jpg scan_box=509,860,707,937 size=700x272 on=G02
2026-12-02 10:09:11 UTC  CROP  P11 P11_c01.jpg scan_box=1073,779,1354,861 size=700x204
2026-12-02 10:09:11 UTC  CROP  P13 P13_c01.jpg scan_box=168,1041,252,1129 size=668x700
2026-12-02 10:09:11 UTC  CROP  P14 P14_c01.jpg scan_box=494,1010,866,1095 size=700x160
2026-12-02 10:09:11 UTC  CROP  P16 P16_c01.jpg scan_box=935,993,1501,1071 size=700x96
2026-12-02 10:09:12 UTC  CROP  P17 P17_c01.jpg scan_box=1095,1066,1480,1138 size=700x131
2026-12-02 10:09:12 UTC  CROP  P18 P18_c01.jpg scan_box=243,1112,466,1211 size=700x311
2026-12-02 10:09:12 UTC  CROP  P19 P19_c01.jpg scan_box=502,1112,853,1217 size=700x209
2026-12-02 10:09:12 UTC  CROP  P20 P20_c01.jpg scan_box=816,1097,946,1193 size=700x517
2026-12-02 10:09:12 UTC  CROP  P21 P21_c01.jpg scan_box=1356,1048,1646,1169 size=700x292
2026-12-02 10:09:12 UTC  CROP  P22 P22_c01.jpg scan_box=875,1205,1038,1286 size=700x348
2026-12-02 10:09:12 UTC  CROP  P23 P23_c01.jpg scan_box=152,1352,630,1497 size=700x212 on=page.jpg
2026-12-02 10:09:13 UTC  CROP  P24 P24_c01.jpg scan_box=435,1344,760,1505 size=700x347 on=page.jpg
2026-12-02 10:09:13 UTC  CROP  P25 P25_c01.jpg scan_box=756,1611,1421,2055 size=700x467 on=page.jpg
2026-12-02 10:11:56 UTC  READINGS  places=18 letters=35 seen_sha256=27b6b9995b2bc36567e7f217eb42e3a149124cab4cb46312c3558493316876f2
2026-12-02 10:15:31 UTC  CROP  X01 X01_c01.jpg scan_box=616,770,1126,856 size=700x118 on=G02
2026-12-02 10:15:31 UTC  CROP  X02 X02_c01.jpg scan_box=1486,986,1654,1059 size=700x304 on=G02
2026-12-02 10:15:32 UTC  CROP  P04 P04_c01.jpg scan_box=382,281,700,391 size=700x242 on=G01
2026-12-02 10:17:07 UTC  APPLY  places=18 changed=10 page_sha256=9e3f1623eb748d47cd3c2b247b1c6e821d84ac80e1bf72e5760f7309b8f46107 answers_sha256=201463d2e821eb555b483b47039a04e15bf26aa27d06fb7a423b12dec5fbfb30 unknown_commands=0
2026-12-02 10:17:07 UTC  DONE  all conditions hold
2026-12-02 10:19:07 UTC  DONE  all conditions hold
```
