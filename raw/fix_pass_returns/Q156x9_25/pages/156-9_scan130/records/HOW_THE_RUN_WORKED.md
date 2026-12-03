# How the run worked: Q156x9_25_156-9_130

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_25_156-9_130

Page: cote 156-9, scan 130. Written by tools/done.py from out/progress.log, 2026-12-03 14:46:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:35:17 UTC  PLACES  places=26 pictures=6 his=0 placed_by_map=33
2026-12-03 14:38:08 UTC  CROP  P01 P01_c01.jpg scan_box=210,136,820,226 size=700x103
2026-12-03 14:38:08 UTC  CROP  P03 P03_c01.jpg scan_box=230,467,313,564 size=599x700
2026-12-03 14:38:08 UTC  CROP  P06 P06_c01.jpg scan_box=638,555,811,637 size=700x332
2026-12-03 14:38:08 UTC  CROP  P08 P08_c01.jpg scan_box=692,707,987,782 size=700x178
2026-12-03 14:38:08 UTC  CROP  P09 P09_c01.jpg scan_box=911,998,970,1055 size=700x676
2026-12-03 14:38:08 UTC  CROP  P10 P10_c01.jpg scan_box=1000,972,1071,1045 size=681x700
2026-12-03 14:38:09 UTC  CROP  P11 P11_c01.jpg scan_box=1120,979,1184,1053 size=605x700
2026-12-03 14:38:09 UTC  CROP  P15 P15_c01.jpg scan_box=1315,1151,1494,1220 size=700x270
2026-12-03 14:38:09 UTC  CROP  P17 P17_c01.jpg scan_box=566,1419,782,1538 size=700x386
2026-12-03 14:38:09 UTC  CROP  P18 P18_c01.jpg scan_box=1039,1520,1204,1619 size=700x420
2026-12-03 14:38:09 UTC  CROP  P19 P19_c01.jpg scan_box=1085,1619,1277,1710 size=700x332
2026-12-03 14:38:10 UTC  CROP  P19 P19_c02.jpg scan_box=1400,1617,1555,1697 size=700x361
2026-12-03 14:38:10 UTC  CROP  P20 P20_c01.jpg scan_box=537,1752,828,1833 size=700x195
2026-12-03 14:38:10 UTC  CROP  P20 P20_c02.jpg scan_box=1139,1712,1364,1797 size=700x264
2026-12-03 14:38:10 UTC  CROP  P22 P22_c01.jpg scan_box=865,1931,989,2042 size=700x627
2026-12-03 14:38:10 UTC  CROP  P23 P23_c01.jpg scan_box=269,2064,354,2155 size=654x700
2026-12-03 14:38:10 UTC  CROP  P24 P24_c01.jpg scan_box=516,2039,599,2130 size=638x700
2026-12-03 14:38:11 UTC  CROP  P25 P25_c01.jpg scan_box=958,2048,1285,2137 size=700x191
2026-12-03 14:39:38 UTC  CROP  P26 P26_c01.jpg scan_box=705,2237,1007,2310 size=700x169
2026-12-03 14:39:38 UTC  CROP  P27 P27_c01.jpg scan_box=1348,2198,1549,2313 size=700x400
2026-12-03 14:39:38 UTC  CROP  P28 P28_c01.jpg scan_box=1450,2253,1608,2295 size=700x186
2026-12-03 14:39:39 UTC  CROP  P29 P29_c01.jpg scan_box=335,2297,505,2356 size=700x243
2026-12-03 14:39:39 UTC  CROP  P30 P30_c01.jpg scan_box=553,2307,756,2350 size=700x148
2026-12-03 14:39:39 UTC  CROP  P32 P32_c01.jpg scan_box=949,2302,1058,2345 size=700x276
2026-12-03 14:39:39 UTC  CROP  P33 P33_c01.jpg scan_box=1086,2288,1262,2350 size=700x247
2026-12-03 14:39:39 UTC  CROP  P34 P34_c01.jpg scan_box=11,7,351,183 size=700x362 on=page.jpg
2026-12-03 14:39:39 UTC  CROP  P35 P35_c01.jpg scan_box=7,151,247,503 size=477x700 on=page.jpg
2026-12-03 14:39:39 UTC  CROP  P35 P35_c02.jpg scan_box=15,215,355,610 size=603x700 on=page.jpg
2026-12-03 14:42:13 UTC  READINGS  places=26 letters=48 seen_sha256=d6736264cbc36d94faadbdd520e6ae73d0f2207d9f2ea2bd5f8899e4e6928769
2026-12-03 14:44:09 UTC  CROP  P08 P08_c02.jpg scan_box=515,806,591,888 size=649x700 on=G02
2026-12-03 14:44:09 UTC  CROP  P35 P35_c03.jpg scan_box=15,11,191,144 size=700x529 on=page.jpg
2026-12-03 14:44:09 UTC  CROP  P34 P34_c02.jpg scan_box=11,7,351,598 size=403x700 on=page.jpg
2026-12-03 14:46:47 UTC  APPLY  places=26 changed=10 page_sha256=de216d1df5e18955f6aca3a6e4e2b96d218f36c44fe90c1993bf2f17a267d5c4 answers_sha256=f875a29c6a4a9e6608c5e410a1f601c565fd0c9f6faf08f9c981b22c3213dd40 unknown_commands=0
2026-12-03 14:46:47 UTC  DONE  all conditions hold
```
