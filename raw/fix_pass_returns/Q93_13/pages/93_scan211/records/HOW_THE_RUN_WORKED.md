# How the run worked: Q93_13_93_211

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_13_93_211

Page: cote 93, scan 211. Written by tools/done.py from out/progress.log, 2026-12-02 09:42:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:04:54 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=25
2026-12-02 09:06:00 UTC  CROP  P01 P01_c01.jpg scan_box=514,110,861,211 size=700x204
2026-12-02 09:06:01 UTC  CROP  P01 P01_c02.jpg scan_box=931,108,1343,212 size=700x177
2026-12-02 09:06:01 UTC  CROP  P02 P02_c01.jpg scan_box=694,227,775,271 size=700x380
2026-12-02 09:06:01 UTC  CROP  P03 P03_c01.jpg scan_box=1060,212,1177,271 size=700x353
2026-12-02 09:06:01 UTC  CROP  P05 P05_c01.jpg scan_box=1148,282,1469,341 size=700x129
2026-12-02 09:06:01 UTC  CROP  P06 P06_c01.jpg scan_box=1012,365,1125,447 size=700x508
2026-12-02 09:06:01 UTC  CROP  P09 P09_c01.jpg scan_box=410,883,619,934 size=700x171
2026-12-02 09:06:02 UTC  CROP  P10 P10_c01.jpg scan_box=261,963,620,1047 size=700x164
2026-12-02 09:06:02 UTC  CROP  P11 P11_c01.jpg scan_box=610,919,792,1035 size=700x446
2026-12-02 09:06:02 UTC  CROP  P13 P13_c01.jpg scan_box=381,1159,482,1226 size=700x464
2026-12-02 09:06:02 UTC  CROP  P15 P15_c01.jpg scan_box=1129,1145,1374,1226 size=700x231
2026-12-02 09:06:02 UTC  CROP  P16 P16_c01.jpg scan_box=1200,1248,1345,1314 size=700x319
2026-12-02 09:06:02 UTC  CROP  P18 P18_c01.jpg scan_box=677,1546,798,1609 size=700x364
2026-12-02 09:06:03 UTC  CROP  P20 P20_c01.jpg scan_box=595,1867,1031,1938 size=700x114
2026-12-02 09:06:03 UTC  CROP  P21 P21_c01.jpg scan_box=1528,1866,1637,1934 size=700x437
2026-12-02 09:06:03 UTC  CROP  P21 P21_c02.jpg scan_box=296,1922,917,2028 size=700x119
2026-12-02 09:06:03 UTC  CROP  P21 P21_c03.jpg scan_box=895,1914,1638,2010 size=700x90
2026-12-02 09:06:03 UTC  CROP  P22 P22_c01.jpg scan_box=414,2035,521,2102 size=700x438
2026-12-02 09:06:03 UTC  CROP  P23 P23_c01.jpg scan_box=687,2022,780,2083 size=700x459
2026-12-02 09:06:03 UTC  CROP  P25 P25_c01.jpg scan_box=1273,2010,1498,2093 size=700x258
2026-12-02 09:07:41 UTC  READINGS  places=17 letters=34 seen_sha256=3d77ada3c409adf3b336ea3c0ec50c6035755ce66bd1cef3a4ec2b114b614901
2026-12-02 09:09:11 UTC  CROP  P06 P06_c02.jpg scan_box=1061,377,1120,426 size=700x581
2026-12-02 09:10:20 UTC  APPLY  places=17 changed=7 page_sha256=fd550924d169d77c8984de0efa6631680698e2ab69a097408d743ccd24501613 answers_sha256=e0cf8a52947ff3dcf02c3eefde9286db8e867e434741fdd91065565d364cab8f unknown_commands=0
2026-12-02 09:10:20 UTC  DONE  all conditions hold
2026-12-02 09:38:39 UTC  APPLY  places=17 changed=7 page_sha256=634c40e7bb8951b81582511708c0668d7a6cfd4a007480ee927d90cd585326d3 answers_sha256=28889c992ec0294e625bf89f3298bf1b82bd836776431b179821f5c3a991150d unknown_commands=0
2026-12-02 09:38:39 UTC  DONE  all conditions hold
2026-12-02 09:42:02 UTC  DONE  all conditions hold
```
