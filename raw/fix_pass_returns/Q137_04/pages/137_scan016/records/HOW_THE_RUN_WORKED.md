# How the run worked: Q137_04_137_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_04_137_016

Page: cote 137, scan 16. Written by tools/done.py from out/progress.log, 2026-12-03 14:40:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| changed, without a close-up | 3 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: P02 (none (G02 x1.00)), P04 (none (G02 x1.00)), P20 (none (G08 x1.00)).

## The log

```
2026-12-03 14:28:32 UTC  PLACES  places=22 pictures=9 his=0 placed_by_map=24
2026-12-03 14:29:47 UTC  CROP  P01 P01_c01.jpg scan_box=177,40,790,133 size=700x106 on=page.jpg
2026-12-03 14:29:47 UTC  CROP  P01 P01_c02.jpg scan_box=760,48,1395,129 size=700x89 on=page.jpg
2026-12-03 14:29:47 UTC  CROP  P05 P05_c01.jpg scan_box=227,379,701,498 size=700x176
2026-12-03 14:29:48 UTC  CROP  P05 P05_c02.jpg scan_box=711,361,1355,457 size=700x104
2026-12-03 14:29:48 UTC  CROP  P06 P06_c01.jpg scan_box=432,487,942,585 size=700x135 on=G03
2026-12-03 14:29:49 UTC  CROP  P07 P07_c01.jpg scan_box=1055,475,1491,568 size=700x149 on=G03
2026-12-03 14:29:49 UTC  CROP  P08 P08_c01.jpg scan_box=251,615,402,696 size=700x375 on=G03
2026-12-03 14:29:49 UTC  CROP  P09 P09_c01.jpg scan_box=589,627,672,681 size=700x455
2026-12-03 14:29:50 UTC  CROP  P11 P11_c01.jpg scan_box=480,806,980,907 size=700x141
2026-12-03 14:29:50 UTC  CROP  P11 P11_c02.jpg scan_box=476,891,989,985 size=700x128
2026-12-03 14:29:51 UTC  CROP  P11 P11_c03.jpg scan_box=485,974,1005,1098 size=700x167
2026-12-03 14:29:51 UTC  CROP  P12 P12_c01.jpg scan_box=285,1105,661,1173 size=700x127
2026-12-03 14:29:51 UTC  CROP  P13 P13_c01.jpg scan_box=277,1156,354,1229 size=700x664
2026-12-03 14:29:52 UTC  CROP  P16 P16_c01.jpg scan_box=492,1299,1026,1460 size=700x211
2026-12-03 14:29:52 UTC  CROP  P16 P16_c02.jpg scan_box=1094,1307,1421,1459 size=700x325
2026-12-03 14:29:53 UTC  CROP  P16 P16_c03.jpg scan_box=879,1456,1173,1601 size=700x345
2026-12-03 14:29:53 UTC  CROP  P17 P17_c01.jpg scan_box=326,1660,430,1743 size=700x559 on=G08
2026-12-03 14:29:53 UTC  CROP  P18 P18_c01.jpg scan_box=966,1658,1048,1732 size=700x632
2026-12-03 14:29:54 UTC  CROP  P19 P19_c01.jpg scan_box=1039,1649,1298,1740 size=700x246
2026-12-03 14:29:54 UTC  CROP  P21 P21_c01.jpg scan_box=685,1978,840,2044 size=700x298
2026-12-03 14:29:55 UTC  CROP  P22 P22_c01.jpg scan_box=1027,1969,1304,2042 size=700x184
2026-12-03 14:29:55 UTC  CROP  P23 P23_c01.jpg scan_box=522,2056,731,2128 size=700x241
2026-12-03 14:29:55 UTC  CROP  P24 P24_c01.jpg scan_box=865,2047,965,2113 size=700x462
2026-12-03 14:29:56 UTC  CROP  P25 P25_c01.jpg scan_box=46,460,690,554 size=700x102 on=G03
2026-12-03 14:31:09 UTC  CROP  P11 P11_c04.jpg scan_box=1014,799,1452,968 size=700x270
2026-12-03 14:32:43 UTC  READINGS  places=22 letters=41 seen_sha256=db74f38e8a5dbd2109396fa44b3dd73846782894f355ba9d74abd5e44de1a3a3
2026-12-03 14:34:44 UTC  CROP  X01 X01_c01.jpg scan_box=469,1642,961,1734 size=700x131 on=G08
2026-12-03 14:34:44 UTC  CROP  X02 X02_c01.jpg scan_box=326,1733,889,1810 size=700x96 on=G08
2026-12-03 14:34:44 UTC  CROP  X03 X03_c01.jpg scan_box=1025,129,1469,207 size=700x123 on=page.jpg
2026-12-03 14:37:13 UTC  APPLY  places=22 changed=17 page_sha256=6e52f7584fb33470bd379a752c88c86b33b2bc5241277c21637a3b1c46756115 answers_sha256=2c8ed2e4291206ee573039f2539c5106fdb27dfbc21a7ed2f41de509e6e30f32 unknown_commands=0
2026-12-03 14:37:13 UTC  DONE  all conditions hold
2026-12-03 14:40:08 UTC  DONE  all conditions hold
```
