# How the run worked: Q31_04_31_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_04_31_074

Page: cote 31, scan 74. Written by tools/done.py from out/progress.log, 2026-12-02 09:18:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 6 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 23 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 18 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:50:13 UTC  PLACES  places=31 pictures=7 his=0 placed_by_map=39
2026-12-02 08:51:17 UTC  CROP  P01 P01_c01.jpg scan_box=200,164,461,232 size=700x182
2026-12-02 08:51:17 UTC  CROP  P02 P02_c01.jpg scan_box=219,230,635,324 size=700x158 on=G02
2026-12-02 08:51:17 UTC  CROP  P04 P04_c01.jpg scan_box=1318,344,1657,426 size=700x169
2026-12-02 08:51:18 UTC  CROP  P05 P05_c01.jpg scan_box=713,423,1057,487 size=700x130
2026-12-02 08:51:18 UTC  CROP  P06 P06_c01.jpg scan_box=1318,424,1500,489 size=700x250
2026-12-02 08:51:18 UTC  CROP  P07 P07_c01.jpg scan_box=238,471,905,538 size=700x70
2026-12-02 08:51:18 UTC  CROP  P09 P09_c01.jpg scan_box=745,572,1077,652 size=700x169
2026-12-02 08:51:18 UTC  CROP  P10 P10_c01.jpg scan_box=322,640,473,687 size=700x218
2026-12-02 08:51:18 UTC  CROP  P11 P11_c01.jpg scan_box=453,638,703,684 size=700x129
2026-12-02 08:51:19 UTC  CROP  P15 P15_c01.jpg scan_box=827,679,1029,734 size=700x191
2026-12-02 08:51:19 UTC  CROP  P16 P16_c01.jpg scan_box=517,768,775,846 size=700x212
2026-12-02 08:51:19 UTC  CROP  P17 P17_c01.jpg scan_box=1227,761,1410,874 size=700x432
2026-12-02 08:51:19 UTC  CROP  P18 P18_c01.jpg scan_box=258,869,528,960 size=700x236
2026-12-02 08:51:19 UTC  CROP  P20 P20_c01.jpg scan_box=1210,1011,1562,1130 size=700x237
2026-12-02 08:51:19 UTC  CROP  P22 P22_c01.jpg scan_box=166,1170,672,1289 size=700x165
2026-12-02 08:51:19 UTC  CROP  P23 P23_c01.jpg scan_box=612,1111,1195,1197 size=700x103
2026-12-02 08:51:20 UTC  CROP  P24 P24_c01.jpg scan_box=1174,1257,1319,1334 size=700x372
2026-12-02 08:51:20 UTC  CROP  P25 P25_c01.jpg scan_box=1439,1258,1658,1342 size=700x268
2026-12-02 08:51:20 UTC  CROP  P27 P27_c01.jpg scan_box=20,1303,409,1458 size=700x279
2026-12-02 08:51:20 UTC  CROP  P28 P28_c01.jpg scan_box=1209,1343,1277,1411 size=700x700
2026-12-02 08:51:20 UTC  CROP  P29 P29_c01.jpg scan_box=517,1450,684,1548 size=700x411
2026-12-02 08:51:20 UTC  CROP  P31 P31_c01.jpg scan_box=709,1541,1010,1618 size=700x179
2026-12-02 08:51:21 UTC  CROP  P34 P34_c01.jpg scan_box=468,1628,794,1708 size=700x172
2026-12-02 08:51:21 UTC  CROP  P35 P35_c01.jpg scan_box=1018,1697,1352,1802 size=700x220
2026-12-02 08:51:21 UTC  CROP  P36 P36_c01.jpg scan_box=902,1849,1389,1930 size=700x116
2026-12-02 08:51:21 UTC  CROP  P36 P36_c02.jpg scan_box=648,1921,1285,2000 size=700x87
2026-12-02 08:51:21 UTC  CROP  P37 P37_c01.jpg scan_box=1285,1993,1613,2053 size=700x128
2026-12-02 08:51:21 UTC  CROP  P39 P39_c01.jpg scan_box=1223,2047,1405,2098 size=700x196
2026-12-02 08:51:22 UTC  CROP  P40 P40_c01.jpg scan_box=1283,53,1628,223 size=700x345 on=G01
2026-12-02 08:51:22 UTC  CROP  P41 P41_c01.jpg scan_box=27,394,244,764 size=411x700 on=G02
2026-12-02 08:52:24 UTC  CROP  P24 P24_c02.jpg scan_box=774,1250,1161,1342 size=700x166
2026-12-02 08:52:24 UTC  CROP  P35 P35_c02.jpg scan_box=533,1696,786,1771 size=700x208
2026-12-02 08:52:25 UTC  CROP  P23 P23_c02.jpg scan_box=804,1116,958,1171 size=700x250
2026-12-02 08:52:25 UTC  CROP  P04 P04_c02.jpg scan_box=1443,347,1564,421 size=700x428
2026-12-02 08:53:11 UTC  READINGS  places=31 letters=61 seen_sha256=f3fc7030f63b1e8ac588ba5b9f8e9f172915783f10ed386e67652cd45da2872b
2026-12-02 08:54:25 UTC  CROP  P02 P02_c02.jpg scan_box=1283,55,1629,223 size=700x340 on=G01
2026-12-02 08:54:25 UTC  CROP  P40 P40_c02.jpg scan_box=27,394,244,764 size=411x700 on=G02
2026-12-02 08:54:25 UTC  CROP  P41 P41_c02.jpg scan_box=1285,58,1629,223 size=700x336 on=G01
2026-12-02 08:55:09 UTC  CROP  X01 X01_c01.jpg scan_box=242,421,685,488 size=700x106 on=G02
2026-12-02 08:56:38 UTC  APPLY  places=31 changed=12 page_sha256=b058e95311363f50655e4d918cfc5273b649a0f16527d4655aa62001ca5017cf answers_sha256=a3a5532debe65d1fff3ea18b16e8c54c40ef03b4854b771c34401e00e75b56c1 unknown_commands=0
2026-12-02 08:56:38 UTC  DONE  all conditions hold
2026-12-02 09:14:20 UTC  APPLY  places=31 changed=12 page_sha256=17ad446567105b86b5f507c992346ee793f33a5e4db960608ec25506803b3335 answers_sha256=1a40d87edba886b269fcffe8d078fcb2d70063761d67fbe37f9ecd856f2b4dea unknown_commands=0
2026-12-02 09:14:20 UTC  DONE  all conditions hold
2026-12-02 09:18:19 UTC  DONE  all conditions hold
```
