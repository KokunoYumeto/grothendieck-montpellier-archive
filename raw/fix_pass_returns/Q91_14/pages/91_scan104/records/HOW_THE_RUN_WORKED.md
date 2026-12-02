# How the run worked: Q91_14_91_104

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_14_91_104

Page: cote 91, scan 104. Written by tools/done.py from out/progress.log, 2026-12-02 09:41:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 10 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 19 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 16 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:41:35 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=41
2026-12-02 08:43:13 UTC  CROP  P03 P03_c01.jpg scan_box=682,162,869,221 size=700x221
2026-12-02 08:43:13 UTC  CROP  P05 P05_c01.jpg scan_box=664,390,1106,461 size=700x112
2026-12-02 08:43:13 UTC  CROP  P07 P07_c01.jpg scan_box=245,462,499,521 size=700x163
2026-12-02 08:43:14 UTC  CROP  P08 P08_c01.jpg scan_box=186,534,341,601 size=700x303
2026-12-02 08:43:14 UTC  CROP  P11 P11_c01.jpg scan_box=1469,624,1599,691 size=700x361
2026-12-02 08:43:14 UTC  CROP  P12 P12_c01.jpg scan_box=518,771,758,825 size=700x158
2026-12-02 08:43:14 UTC  CROP  P13 P13_c01.jpg scan_box=987,751,1266,816 size=700x163
2026-12-02 08:43:14 UTC  CROP  P14 P14_c01.jpg scan_box=419,818,582,897 size=700x339
2026-12-02 08:43:14 UTC  CROP  P15 P15_c01.jpg scan_box=601,832,788,907 size=700x281
2026-12-02 08:43:14 UTC  CROP  P18 P18_c01.jpg scan_box=567,962,644,1036 size=700x673
2026-12-02 08:43:15 UTC  CROP  P19 P19_c01.jpg scan_box=1004,913,1621,1038 size=700x142
2026-12-02 08:43:15 UTC  CROP  P20 P20_c01.jpg scan_box=586,1041,830,1114 size=700x209
2026-12-02 08:43:15 UTC  CROP  P23 P23_c01.jpg scan_box=714,1113,926,1188 size=700x248
2026-12-02 08:43:15 UTC  CROP  P26 P26_c01.jpg scan_box=542,1250,803,1313 size=700x169
2026-12-02 08:43:15 UTC  CROP  P28 P28_c01.jpg scan_box=557,1294,966,1358 size=700x110
2026-12-02 08:43:15 UTC  CROP  P29 P29_c01.jpg scan_box=1137,1270,1307,1335 size=700x268
2026-12-02 08:43:16 UTC  CROP  P30 P30_c01.jpg scan_box=448,1341,516,1388 size=700x484
2026-12-02 08:43:16 UTC  CROP  P33 P33_c01.jpg scan_box=804,1394,943,1469 size=700x378
2026-12-02 08:43:16 UTC  CROP  P34 P34_c01.jpg scan_box=1371,1403,1498,1457 size=700x298
2026-12-02 08:43:16 UTC  CROP  P35 P35_c01.jpg scan_box=826,1462,1400,1540 size=700x95
2026-12-02 08:43:16 UTC  CROP  P36 P36_c01.jpg scan_box=1169,1684,1308,1778 size=700x473
2026-12-02 08:43:16 UTC  CROP  P38 P38_c01.jpg scan_box=1412,1798,1536,1877 size=700x446
2026-12-02 08:43:16 UTC  CROP  P38 P38_c02.jpg scan_box=814,1803,1038,1869 size=700x206
2026-12-02 08:43:17 UTC  CROP  P39 P39_c01.jpg scan_box=683,1904,887,1958 size=700x185
2026-12-02 08:43:17 UTC  CROP  P40 P40_c01.jpg scan_box=548,1965,694,2039 size=700x355
2026-12-02 08:43:17 UTC  CROP  P41 P41_c01.jpg scan_box=888,2007,985,2087 size=700x577
2026-12-02 08:43:17 UTC  CROP  P42 P42_c01.jpg scan_box=19,494,206,685 size=685x700 on=page.jpg
2026-12-02 08:45:12 UTC  READINGS  places=28 letters=54 seen_sha256=aa13131a5ae0af152bcd3c201dd6318734f5f4051af400de8c734aceadbd3a0b
2026-12-02 08:46:51 UTC  CROP  P04 P04_c01.jpg scan_box=885,314,1065,393 size=700x307
2026-12-02 08:46:52 UTC  CROP  P05 P05_c02.jpg scan_box=856,397,1105,461 size=700x180
2026-12-02 08:46:52 UTC  CROP  P35 P35_c02.jpg scan_box=385,1473,649,1556 size=700x220
2026-12-02 08:48:17 UTC  CROP  P23 P23_c02.jpg scan_box=823,1102,1115,1187 size=700x204
2026-12-02 08:49:47 UTC  APPLY  places=28 changed=11 page_sha256=96b3dbe0fa9fb1cddf1498e83afbeab80a66d9551d03d2496ba8e8423f88f746 answers_sha256=f1807748fd32de55ee2cf2c55a62b0ff33225ad0f80906e041c26dbef5c6a005 unknown_commands=0
2026-12-02 08:49:47 UTC  DONE  all conditions hold
2026-12-02 09:40:42 UTC  DONE  all conditions hold
2026-12-02 09:41:54 UTC  DONE  all conditions hold
```
