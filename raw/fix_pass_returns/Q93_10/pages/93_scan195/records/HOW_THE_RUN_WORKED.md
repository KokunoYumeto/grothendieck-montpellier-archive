# How the run worked: Q93_10_93_195

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_10_93_195

Page: cote 93, scan 195. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 7 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 21 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 19 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:33:20 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=37
2026-12-02 08:34:47 UTC  CROP  P01 P01_c01.jpg scan_box=582,52,841,140 size=700x238
2026-12-02 08:34:47 UTC  CROP  P02 P02_c01.jpg scan_box=863,69,981,135 size=700x392
2026-12-02 08:34:48 UTC  CROP  P03 P03_c01.jpg scan_box=920,69,1193,137 size=700x174
2026-12-02 08:34:48 UTC  CROP  P04 P04_c01.jpg scan_box=761,119,1117,178 size=700x116
2026-12-02 08:34:48 UTC  CROP  P05 P05_c01.jpg scan_box=1309,165,1627,229 size=700x141
2026-12-02 08:34:48 UTC  CROP  P08 P08_c01.jpg scan_box=45,276,444,440 size=700x288
2026-12-02 08:34:48 UTC  CROP  P09 P09_c01.jpg scan_box=931,411,1011,465 size=700x472
2026-12-02 08:34:48 UTC  CROP  P10 P10_c01.jpg scan_box=1217,405,1418,471 size=700x230
2026-12-02 08:34:49 UTC  CROP  P11 P11_c01.jpg scan_box=277,610,489,702 size=700x304
2026-12-02 08:34:49 UTC  CROP  P12 P12_c01.jpg scan_box=273,801,538,894 size=700x246
2026-12-02 08:34:49 UTC  CROP  P13 P13_c01.jpg scan_box=549,780,634,851 size=700x585
2026-12-02 08:34:49 UTC  CROP  P14 P14_c01.jpg scan_box=894,766,1099,868 size=700x348
2026-12-02 08:34:49 UTC  CROP  P15 P15_c01.jpg scan_box=1545,784,1629,852 size=700x567
2026-12-02 08:34:49 UTC  CROP  P17 P17_c01.jpg scan_box=526,984,829,1055 size=700x164
2026-12-02 08:34:50 UTC  CROP  P19 P19_c01.jpg scan_box=1187,957,1491,1024 size=700x154
2026-12-02 08:34:50 UTC  CROP  P20 P20_c01.jpg scan_box=1186,1051,1564,1122 size=700x131
2026-12-02 08:34:50 UTC  CROP  P23 P23_c01.jpg scan_box=1040,1301,1397,1384 size=700x163
2026-12-02 08:34:50 UTC  CROP  P24 P24_c01.jpg scan_box=939,1442,1128,1514 size=700x267
2026-12-02 08:34:50 UTC  CROP  P26 P26_c01.jpg scan_box=320,1633,400,1700 size=700x586
2026-12-02 08:34:51 UTC  CROP  P27 P27_c01.jpg scan_box=669,1681,745,1748 size=700x617
2026-12-02 08:34:51 UTC  CROP  P29 P29_c01.jpg scan_box=1371,1668,1579,1736 size=700x229
2026-12-02 08:34:51 UTC  CROP  P30 P30_c01.jpg scan_box=350,1757,589,1845 size=700x258
2026-12-02 08:34:51 UTC  CROP  P37 P37_c01.jpg scan_box=1262,2059,1627,2139 size=700x153
2026-12-02 08:34:51 UTC  CROP  P38 P38_c01.jpg scan_box=40,322,266,444 size=700x378 on=G01
2026-12-02 08:34:52 UTC  CROP  P39 P39_c01.jpg scan_box=31,1989,326,2131 size=700x337 on=G05
2026-12-02 08:34:52 UTC  CROP  X01 X01_c01.jpg scan_box=681,2032,1091,2106 size=700x126 on=G05
2026-12-02 08:36:19 UTC  READINGS  places=25 letters=50 seen_sha256=22201c7487dbf66910bcf139cb638a7fe9744565df7510510e1c6bcfcc20fcd4
2026-12-02 08:43:13 UTC  CROP  P38 P38_c02.jpg scan_box=38,1997,322,2129 size=700x325 on=G05
2026-12-02 08:43:13 UTC  CROP  P39 P39_c02.jpg scan_box=46,322,272,445 size=700x381 on=G01
2026-12-02 08:43:13 UTC  CROP  X02 X02_c01.jpg scan_box=1263,2062,1407,2115 size=700x258 on=G05
2026-12-02 08:45:11 UTC  APPLY  places=25 changed=8 page_sha256=2a7abb83940fce00d64b028b738fd986d8c2ffbdc25732b4badcdb3fb766b174 answers_sha256=1e0a07b65cb1696f8bcc349aeac7e175fea5b6d30a9d0be05c48e18563962932 unknown_commands=0
2026-12-02 08:45:12 UTC  DONE  all conditions hold
2026-12-02 09:05:33 UTC  DONE  all conditions hold
```
