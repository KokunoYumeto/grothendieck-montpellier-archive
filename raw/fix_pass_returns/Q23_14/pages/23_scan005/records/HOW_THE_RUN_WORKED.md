# How the run worked: Q23_14_23_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_14_23_005

Page: cote 23, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:44:34 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=30
2026-12-02 12:46:25 UTC  CROP  P01 P01_c01.jpg scan_box=426,133,690,244 size=700x294
2026-12-02 12:46:26 UTC  CROP  P01 P01_c02.jpg scan_box=686,124,957,249 size=700x323
2026-12-02 12:46:27 UTC  CROP  P03 P03_c01.jpg scan_box=378,352,516,433 size=700x411
2026-12-02 12:46:28 UTC  CROP  P04 P04_c01.jpg scan_box=521,358,602,414 size=700x484
2026-12-02 12:46:29 UTC  CROP  P05 P05_c01.jpg scan_box=360,455,793,579 size=700x200
2026-12-02 12:46:30 UTC  CROP  P05 P05_c02.jpg scan_box=1089,432,1458,554 size=700x231
2026-12-02 12:46:30 UTC  CROP  P06 P06_c01.jpg scan_box=299,589,604,671 size=700x188
2026-12-02 12:46:48 UTC  CROP  P07 P07_c01.jpg scan_box=861,642,1295,742 size=700x161
2026-12-02 12:46:52 UTC  CROP  P10 P10_c01.jpg scan_box=1241,704,1672,799 size=700x154 on=page.jpg
2026-12-02 12:46:53 UTC  CROP  P13 P13_c01.jpg scan_box=802,918,1190,1037 size=700x215
2026-12-02 12:46:55 UTC  CROP  P13 P13_c02.jpg scan_box=1183,939,1550,1028 size=700x170
2026-12-02 12:46:56 UTC  CROP  P16 P16_c01.jpg scan_box=540,1493,803,1565 size=700x192
2026-12-02 12:47:47 UTC  CROP  P20 P20_c01.jpg scan_box=603,1702,801,1788 size=700x304
2026-12-02 12:47:48 UTC  CROP  P20 P20_c02.jpg scan_box=796,1654,1107,1774 size=700x270
2026-12-02 12:47:48 UTC  CROP  P22 P22_c01.jpg scan_box=1304,1730,1452,1826 size=700x454
2026-12-02 12:47:49 UTC  CROP  P24 P24_c01.jpg scan_box=456,1852,526,1904 size=700x520
2026-12-02 12:47:50 UTC  CROP  P25 P25_c01.jpg scan_box=851,1835,1006,1892 size=700x257
2026-12-02 12:47:51 UTC  CROP  P26 P26_c01.jpg scan_box=1036,1805,1336,1891 size=700x201
2026-12-02 12:47:51 UTC  CROP  P27 P27_c01.jpg scan_box=363,1903,670,2002 size=700x226
2026-12-02 12:47:52 UTC  CROP  P29 P29_c01.jpg scan_box=1392,1917,1528,1971 size=700x278
2026-12-02 12:47:52 UTC  CROP  P30 P30_c01.jpg scan_box=351,1983,662,2085 size=700x230
2026-12-02 12:47:53 UTC  CROP  P30 P30_c02.jpg scan_box=877,1973,1086,2069 size=700x322
2026-12-02 12:49:06 UTC  READINGS  places=17 letters=32 seen_sha256=fa4ba9f855e932d0c0f51488535ee98340d94d59b2e0933d0fbe46c73e860ae5
2026-12-02 12:51:16 UTC  CROP  P05 P05_c03.jpg scan_box=624,452,688,511 size=700x645
2026-12-02 12:51:17 UTC  CROP  P05 P05_c04.jpg scan_box=1169,462,1250,552 size=630x700
2026-12-02 12:54:43 UTC  APPLY  places=17 changed=7 page_sha256=1430045b132327d1196a81394ccb780bf1d50a966803878d713af14e12b0cb15 answers_sha256=1b396f91a2e48aea3655d3fc393d21d8c24cef0c785f387000474afcfb67dfec unknown_commands=0
2026-12-02 12:54:43 UTC  DONE  all conditions hold
2026-12-02 13:11:18 UTC  DONE  all conditions hold
```
