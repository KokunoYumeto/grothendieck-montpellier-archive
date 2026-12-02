# How the run worked: Q93_33_93_132

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_33_93_132

Page: cote 93, scan 132. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 1 |
| kept, on a close-up | 11 |
| kept, without a close-up | 3 |

Changed without a close-up: P05 (none (G01 x1.00)).

## The log

```
2026-12-02 09:17:01 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=40
2026-12-02 09:18:10 UTC  CROP  P03 P03_c01.jpg scan_box=173,121,491,199 size=700x172 on=page.jpg
2026-12-02 09:18:11 UTC  CROP  P04 P04_c01.jpg scan_box=812,105,1078,196 size=700x239
2026-12-02 09:18:11 UTC  CROP  P06 P06_c01.jpg scan_box=1134,193,1347,254 size=700x200
2026-12-02 09:18:11 UTC  CROP  P11 P11_c01.jpg scan_box=263,389,484,460 size=700x225
2026-12-02 09:18:11 UTC  CROP  P12 P12_c01.jpg scan_box=460,536,537,610 size=700x673
2026-12-02 09:18:11 UTC  CROP  P14 P14_c01.jpg scan_box=964,605,1062,678 size=700x521
2026-12-02 09:18:11 UTC  CROP  P15 P15_c01.jpg scan_box=1004,553,1480,668 size=700x169 on=page.jpg
2026-12-02 09:18:11 UTC  CROP  P16 P16_c01.jpg scan_box=255,674,680,799 size=700x206
2026-12-02 09:18:12 UTC  CROP  P16 P16_c02.jpg scan_box=697,694,1083,800 size=700x192
2026-12-02 09:18:12 UTC  CROP  P16 P16_c03.jpg scan_box=1078,685,1371,794 size=700x260
2026-12-02 09:18:12 UTC  CROP  P18 P18_c01.jpg scan_box=352,869,493,939 size=700x348
2026-12-02 09:18:12 UTC  CROP  P23 P23_c01.jpg scan_box=1147,1016,1286,1084 size=700x342
2026-12-02 09:18:12 UTC  CROP  P24 P24_c01.jpg scan_box=588,1113,711,1188 size=700x427
2026-12-02 09:18:12 UTC  CROP  P29 P29_c01.jpg scan_box=295,1430,812,1510 size=700x108 on=G04
2026-12-02 09:18:12 UTC  CROP  P31 P31_c01.jpg scan_box=1112,1431,1427,1501 size=700x156
2026-12-02 09:18:13 UTC  CROP  P31 P31_c02.jpg scan_box=306,1516,936,1596 size=700x89
2026-12-02 09:18:13 UTC  CROP  P32 P32_c01.jpg scan_box=985,1502,1270,1586 size=700x206
2026-12-02 09:18:13 UTC  CROP  P36 P36_c01.jpg scan_box=314,1775,416,1852 size=700x528
2026-12-02 09:18:13 UTC  CROP  P37 P37_c01.jpg scan_box=931,1763,1116,1865 size=700x386
2026-12-02 09:18:13 UTC  CROP  P38 P38_c01.jpg scan_box=997,1731,1504,1851 size=700x166
2026-12-02 09:18:13 UTC  CROP  P40 P40_c01.jpg scan_box=431,1984,698,2071 size=700x228
2026-12-02 09:18:13 UTC  CROP  P40 P40_c02.jpg scan_box=682,1969,899,2055 size=700x277
2026-12-02 09:18:14 UTC  CROP  P41 P41_c01.jpg scan_box=22,701,336,1030 size=668x700 on=page.jpg
2026-12-02 09:18:14 UTC  CROP  P42 P42_c01.jpg scan_box=44,1399,388,1728 size=700x669 on=page.jpg
2026-12-02 09:18:14 UTC  CROP  P43 P43_c01.jpg scan_box=33,1624,399,2138 size=498x700 on=page.jpg
2026-12-02 09:19:21 UTC  CROP  P16 P16_c04.jpg scan_box=560,672,704,780 size=700x525
2026-12-02 09:19:21 UTC  CROP  P40 P40_c03.jpg scan_box=533,1989,651,2070 size=700x481
2026-12-02 09:19:21 UTC  CROP  P42 P42_c02.jpg scan_box=29,1410,362,2060 size=359x700 on=page.jpg
2026-12-02 09:20:03 UTC  READINGS  places=25 letters=49 seen_sha256=b2028ad93ac455ce592257700a91fd2e0af56ba3d20b730dd37d9fd58babc94e
2026-12-02 09:22:37 UTC  CROP  X01 X01_c01.jpg scan_box=697,304,843,378 size=700x355 on=G01
2026-12-02 09:22:37 UTC  CROP  X02 X02_c01.jpg scan_box=671,530,752,601 size=700x614 on=G02
2026-12-02 09:22:38 UTC  CROP  X03 X03_c01.jpg scan_box=285,946,384,1019 size=700x516 on=G02
2026-12-02 09:22:38 UTC  CROP  X04 X04_c01.jpg scan_box=815,1851,973,1913 size=700x275 on=G05
2026-12-02 09:22:38 UTC  CROP  X05 X05_c01.jpg scan_box=1022,385,1198,463 size=700x310 on=G01
2026-12-02 09:25:10 UTC  APPLY  places=25 changed=16 page_sha256=253d9451a44a72f9b99b3379d1749625e514cfb55affac3dc2d077b7a5429ed7 answers_sha256=c7443d253ba347273b3671ab44d675d39078556802a7026a8524bd7d2dcf9ea1 unknown_commands=0
2026-12-02 09:25:10 UTC  DONE  all conditions hold
2026-12-02 09:48:26 UTC  DONE  all conditions hold
```
