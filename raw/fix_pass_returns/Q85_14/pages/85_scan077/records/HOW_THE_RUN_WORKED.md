# How the run worked: Q85_14_85_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_14_85_077

Page: cote 85, scan 77. Written by tools/done.py from out/progress.log, 2026-12-02 09:16:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:53:24 UTC  PLACES  places=27 pictures=7 his=0 placed_by_map=43
2026-12-02 08:55:17 UTC  CROP  P01 P01_c01.jpg scan_box=294,81,505,159 size=700x259
2026-12-02 08:55:17 UTC  CROP  P03 P03_c01.jpg scan_box=878,187,969,249 size=700x477
2026-12-02 08:55:18 UTC  CROP  P06 P06_c01.jpg scan_box=238,386,742,459 size=700x101
2026-12-02 08:55:18 UTC  CROP  P07 P07_c01.jpg scan_box=669,405,1072,498 size=700x162
2026-12-02 08:55:18 UTC  CROP  P13 P13_c01.jpg scan_box=544,763,898,834 size=700x140
2026-12-02 08:55:18 UTC  CROP  P15 P15_c01.jpg scan_box=515,818,617,888 size=700x480
2026-12-02 08:55:18 UTC  CROP  P16 P16_c01.jpg scan_box=1080,813,1187,876 size=700x412
2026-12-02 08:55:18 UTC  CROP  P19 P19_c01.jpg scan_box=220,864,425,948 size=700x287
2026-12-02 08:55:19 UTC  CROP  P20 P20_c01.jpg scan_box=448,919,649,995 size=700x265
2026-12-02 08:55:19 UTC  CROP  P21 P21_c01.jpg scan_box=657,901,1142,977 size=700x110
2026-12-02 08:55:19 UTC  CROP  P23 P23_c01.jpg scan_box=1329,916,1407,988 size=700x646
2026-12-02 08:55:19 UTC  CROP  P24 P24_c01.jpg scan_box=229,1019,341,1083 size=700x400
2026-12-02 08:55:19 UTC  CROP  P25 P25_c01.jpg scan_box=229,1018,333,1083 size=700x438
2026-12-02 08:55:19 UTC  CROP  P27 P27_c01.jpg scan_box=476,1039,973,1151 size=700x158
2026-12-02 08:55:20 UTC  CROP  P27 P27_c02.jpg scan_box=975,1022,1447,1097 size=700x111
2026-12-02 08:55:20 UTC  CROP  P29 P29_c01.jpg scan_box=1164,1124,1538,1233 size=700x204
2026-12-02 08:55:20 UTC  CROP  P31 P31_c01.jpg scan_box=641,1222,830,1279 size=700x211
2026-12-02 08:55:20 UTC  CROP  P33 P33_c01.jpg scan_box=1045,1277,1217,1351 size=700x301
2026-12-02 08:55:20 UTC  CROP  P35 P35_c01.jpg scan_box=1431,1385,1622,1455 size=700x257
2026-12-02 08:55:20 UTC  CROP  P37 P37_c01.jpg scan_box=285,1592,806,1747 size=700x208
2026-12-02 08:55:21 UTC  CROP  P37 P37_c02.jpg scan_box=292,1749,572,1814 size=700x162
2026-12-02 08:55:21 UTC  CROP  P38 P38_c01.jpg scan_box=1287,1789,1417,1868 size=700x425 on=G05
2026-12-02 08:55:21 UTC  CROP  P39 P39_c01.jpg scan_box=276,1867,551,1940 size=700x186
2026-12-02 08:55:21 UTC  CROP  P40 P40_c01.jpg scan_box=954,1922,1165,1998 size=700x252
2026-12-02 08:55:21 UTC  CROP  P41 P41_c01.jpg scan_box=281,2027,526,2111 size=700x240
2026-12-02 08:55:21 UTC  CROP  P42 P42_c01.jpg scan_box=296,2098,480,2180 size=700x312
2026-12-02 08:55:22 UTC  CROP  P43 P43_c01.jpg scan_box=518,2200,765,2267 size=700x190
2026-12-02 08:55:22 UTC  CROP  P43 P43_c02.jpg scan_box=723,2156,1018,2218 size=700x147
2026-12-02 08:55:22 UTC  CROP  P44 P44_c01.jpg scan_box=0,211,291,434 size=700x536
2026-12-02 08:55:22 UTC  CROP  P45 P45_c01.jpg scan_box=14,1982,272,2286 size=594x700 on=G07
2026-12-02 08:55:22 UTC  CROP  X01 X01_c01.jpg scan_box=1034,1224,1164,1289 size=700x350 on=G03
2026-12-02 08:57:27 UTC  CROP  P45 P45_c02.jpg scan_box=15,1899,237,2106 size=700x653 on=G06
2026-12-02 08:58:19 UTC  READINGS  places=27 letters=52 seen_sha256=1c3f92b087d58dd9351fa84056c15ab5228820d3f04c53ae276296263d2e2be6
2026-12-02 09:01:29 UTC  APPLY  places=27 changed=12 page_sha256=cfebd164a9df7916c970d4c7d3b25d19101909067d7f4baa7bcde5ffcb306093 answers_sha256=be979304891ba4fef4ece2a6314ab174ab57a19b784127e6ac5600c1e843a5a6 unknown_commands=0
2026-12-02 09:01:30 UTC  DONE  all conditions hold
2026-12-02 09:16:15 UTC  DONE  all conditions hold
```
