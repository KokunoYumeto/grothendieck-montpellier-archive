# How the run worked: Q31_01_31_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_01_31_058

Page: cote 31, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 9 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 22 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 19 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:26:57 UTC  PLACES  places=34 pictures=5 his=0 placed_by_map=37
2026-12-02 09:28:43 UTC  CROP  P01 P01_c01.jpg scan_box=277,74,533,160 size=700x235
2026-12-02 09:28:44 UTC  CROP  P03 P03_c01.jpg scan_box=1092,242,1272,361 size=700x463
2026-12-02 09:28:44 UTC  CROP  P04 P04_c01.jpg scan_box=767,371,982,450 size=700x257
2026-12-02 09:28:44 UTC  CROP  P07 P07_c01.jpg scan_box=1351,657,1571,749 size=700x293
2026-12-02 09:28:44 UTC  CROP  P08 P08_c01.jpg scan_box=177,728,268,819 size=700x700
2026-12-02 09:28:44 UTC  CROP  P09 P09_c01.jpg scan_box=524,732,634,817 size=700x541
2026-12-02 09:28:44 UTC  CROP  P10 P10_c01.jpg scan_box=142,900,583,990 size=700x143
2026-12-02 09:28:45 UTC  CROP  P10 P10_c02.jpg scan_box=638,895,1039,1064 size=700x295
2026-12-02 09:28:45 UTC  CROP  P10 P10_c03.jpg scan_box=1018,907,1440,1012 size=700x174
2026-12-02 09:28:45 UTC  CROP  P11 P11_c01.jpg scan_box=228,1036,761,1125 size=700x117
2026-12-02 09:28:45 UTC  CROP  P13 P13_c01.jpg scan_box=243,1245,786,1332 size=700x112
2026-12-02 09:28:45 UTC  CROP  P17 P17_c01.jpg scan_box=244,1357,515,1439 size=700x212
2026-12-02 09:28:45 UTC  CROP  P19 P19_c01.jpg scan_box=1087,1525,1288,1593 size=700x237
2026-12-02 09:28:46 UTC  CROP  P21 P21_c01.jpg scan_box=972,1577,1137,1675 size=700x416
2026-12-02 09:28:46 UTC  CROP  P22 P22_c01.jpg scan_box=1168,1579,1311,1686 size=700x524
2026-12-02 09:28:46 UTC  CROP  P23 P23_c01.jpg scan_box=1332,1593,1564,1670 size=700x232
2026-12-02 09:28:46 UTC  CROP  P24 P24_c01.jpg scan_box=271,1670,453,1738 size=700x262
2026-12-02 09:28:46 UTC  CROP  P25 P25_c01.jpg scan_box=415,1664,647,1739 size=700x226
2026-12-02 09:28:47 UTC  CROP  P26 P26_c01.jpg scan_box=639,1667,912,1728 size=700x156
2026-12-02 09:28:47 UTC  CROP  P27 P27_c01.jpg scan_box=944,1657,1202,1735 size=700x212
2026-12-02 09:28:47 UTC  CROP  P28 P28_c01.jpg scan_box=1196,1653,1454,1726 size=700x198
2026-12-02 09:28:47 UTC  CROP  P29 P29_c01.jpg scan_box=533,1718,766,1781 size=700x189
2026-12-02 09:28:47 UTC  CROP  P30 P30_c01.jpg scan_box=1055,1718,1335,1789 size=700x178
2026-12-02 09:28:47 UTC  CROP  P31 P31_c01.jpg scan_box=271,1793,539,1873 size=700x209
2026-12-02 09:28:48 UTC  CROP  P32 P32_c01.jpg scan_box=857,1792,1122,1884 size=700x243
2026-12-02 09:28:48 UTC  CROP  P33 P33_c01.jpg scan_box=374,1887,504,1965 size=700x420
2026-12-02 09:28:48 UTC  CROP  P34 P34_c01.jpg scan_box=294,1975,372,2048 size=700x655
2026-12-02 09:28:48 UTC  CROP  P35 P35_c01.jpg scan_box=389,1977,607,2048 size=700x228
2026-12-02 09:28:48 UTC  CROP  P36 P36_c01.jpg scan_box=815,1953,1116,2041 size=700x205
2026-12-02 09:28:48 UTC  CROP  P37 P37_c01.jpg scan_box=729,2089,1096,2165 size=700x145
2026-12-02 09:28:48 UTC  CROP  P38 P38_c01.jpg scan_box=707,2252,992,2324 size=700x177
2026-12-02 09:28:49 UTC  CROP  P39 P39_c01.jpg scan_box=1003,2239,1173,2312 size=700x301
2026-12-02 09:30:54 UTC  READINGS  places=34 letters=67 seen_sha256=68adde89e8ca397812a2121a694b3f6de1e9a4cc61a3ab840c9da8cc39959eff
2026-12-02 09:31:35 UTC  CROP  P01 P01_c02.jpg scan_box=615,69,880,166 size=700x256
2026-12-02 09:31:35 UTC  CROP  P10 P10_c04.jpg scan_box=756,907,990,998 size=700x272
2026-12-02 09:31:35 UTC  CROP  P11 P11_c02.jpg scan_box=490,1037,599,1120 size=700x533
2026-12-02 09:31:35 UTC  CROP  P38 P38_c02.jpg scan_box=864,2252,988,2318 size=700x373
2026-12-02 09:40:53 UTC  APPLY  places=34 changed=11 page_sha256=1c2064cbb13379a46cec3e3823df0ca1fb3996ee2c208eb2b8fe9d2ed76749de answers_sha256=ece3abb5e2c8ee271c5ec961251b827a3d2b07f050d1f9a2714bbe25d9d4b5e6 unknown_commands=0
2026-12-02 09:40:53 UTC  DONE  all conditions hold
2026-12-02 09:40:54 UTC  DONE  all conditions hold
```
