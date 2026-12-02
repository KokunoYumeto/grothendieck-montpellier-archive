# How the run worked: Q85_10_85_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_10_85_054

Page: cote 85, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 12:12:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 1 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 3 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:50:53 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=28
2026-12-02 11:52:21 UTC  CROP  P01 P01_c01.jpg scan_box=563,45,785,139 size=700x296
2026-12-02 11:52:22 UTC  CROP  P03 P03_c01.jpg scan_box=1063,128,1271,211 size=700x279
2026-12-02 11:52:22 UTC  CROP  P04 P04_c01.jpg scan_box=1033,235,1089,290 size=700x688
2026-12-02 11:52:22 UTC  CROP  P06 P06_c01.jpg scan_box=404,306,896,386 size=700x114
2026-12-02 11:52:23 UTC  CROP  P08 P08_c01.jpg scan_box=1164,484,1267,555 size=700x483
2026-12-02 11:52:23 UTC  CROP  P10 P10_c01.jpg scan_box=1334,568,1532,650 size=700x290
2026-12-02 11:52:23 UTC  CROP  P11 P11_c01.jpg scan_box=276,664,496,768 size=700x331
2026-12-02 11:52:23 UTC  CROP  P12 P12_c01.jpg scan_box=405,782,563,868 size=700x381
2026-12-02 11:52:24 UTC  CROP  P13 P13_c01.jpg scan_box=642,768,851,866 size=700x328
2026-12-02 11:52:24 UTC  CROP  P14 P14_c01.jpg scan_box=598,878,837,953 size=700x220
2026-12-02 11:52:24 UTC  CROP  P15 P15_c01.jpg scan_box=913,880,1055,954 size=700x365
2026-12-02 11:52:24 UTC  CROP  P17 P17_c01.jpg scan_box=1196,970,1495,1058 size=700x206
2026-12-02 11:52:24 UTC  CROP  P19 P19_c01.jpg scan_box=304,1264,599,1371 size=700x254
2026-12-02 11:52:25 UTC  CROP  P24 P24_c01.jpg scan_box=658,1561,727,1628 size=700x680
2026-12-02 11:52:25 UTC  CROP  P25 P25_c01.jpg scan_box=538,1646,619,1700 size=700x467
2026-12-02 11:52:25 UTC  CROP  P26 P26_c01.jpg scan_box=695,1714,1032,1913 size=700x413
2026-12-02 11:52:25 UTC  CROP  P27 P27_c01.jpg scan_box=1322,1704,1416,1790 size=700x640
2026-12-02 11:52:26 UTC  CROP  P28 P28_c01.jpg scan_box=1282,1870,1631,1988 size=700x237
2026-12-02 11:52:26 UTC  CROP  P29 P29_c01.jpg scan_box=28,1139,291,1515 size=490x700
2026-12-02 11:52:26 UTC  CROP  P30 P30_c01.jpg scan_box=24,1500,291,1708 size=700x545
2026-12-02 11:52:26 UTC  CROP  P30 P30_c02.jpg scan_box=21,1652,295,1859 size=700x529
2026-12-02 11:54:09 UTC  CROP  P30 P30_c03.jpg scan_box=126,1718,211,1782 size=700x527
2026-12-02 11:54:09 UTC  CROP  X01 X01_c01.jpg scan_box=764,974,1167,1060 size=700x149 on=G02
2026-12-02 11:54:10 UTC  CROP  P19 P19_c02.jpg scan_box=960,1304,1215,1411 size=700x294 on=G03
2026-12-02 11:55:48 UTC  READINGS  places=21 letters=41 seen_sha256=1c7662d5056772f7ef57c72fffe7da74648c45ab6b78fb963bb4a2cd80699d34
2026-12-02 11:58:17 UTC  CROP  P21 P21_c01.jpg scan_box=1509,1451,1630,1533 size=700x474 on=G04
2026-12-02 11:58:17 UTC  CROP  P18 P18_c01.jpg scan_box=1142,1101,1460,1204 size=700x227 on=G03
2026-12-02 11:59:22 UTC  CROP-REFUSED  X01 used=26 cap=24
2026-12-02 12:01:01 UTC  APPLY  places=21 changed=14 page_sha256=2a9f50eadc727ba1c4dec2d4d04bcba5ee8cc5c7d5ba82fb79e58881ec6a693c answers_sha256=c9602e8fca0b51cdd77b152d63387bbf8f5b2f7cc11b470fabf80399f7336c70 unknown_commands=0
2026-12-02 12:01:01 UTC  DONE  all conditions hold
2026-12-02 12:12:27 UTC  DONE  all conditions hold
```
