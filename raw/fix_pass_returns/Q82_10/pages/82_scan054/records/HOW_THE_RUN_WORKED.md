# How the run worked: Q82_10_82_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_10_82_054

Page: cote 82, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 09:22:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 20 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 22 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:02:37 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=31
2026-12-02 09:03:35 UTC  CROP  P01 P01_c01.jpg scan_box=320,45,678,137 size=700x180
2026-12-02 09:03:36 UTC  CROP  P02 P02_c01.jpg scan_box=611,139,1111,222 size=700x116
2026-12-02 09:03:36 UTC  CROP  P02 P02_c02.jpg scan_box=827,238,1194,326 size=700x168
2026-12-02 09:03:37 UTC  CROP  P03 P03_c01.jpg scan_box=1079,348,1202,414 size=700x376
2026-12-02 09:03:37 UTC  CROP  P04 P04_c01.jpg scan_box=1221,317,1417,440 size=700x439
2026-12-02 09:03:38 UTC  CROP  P05 P05_c01.jpg scan_box=835,402,1227,514 size=700x200
2026-12-02 09:03:38 UTC  CROP  P07 P07_c01.jpg scan_box=287,530,684,638 size=700x190
2026-12-02 09:03:38 UTC  CROP  P10 P10_c01.jpg scan_box=824,639,1086,716 size=700x206
2026-12-02 09:03:39 UTC  CROP  P11 P11_c01.jpg scan_box=681,715,994,823 size=700x242
2026-12-02 09:03:39 UTC  CROP  P12 P12_c01.jpg scan_box=1120,704,1293,807 size=700x417
2026-12-02 09:03:40 UTC  CROP  P12 P12_c02.jpg scan_box=1300,710,1493,807 size=700x352
2026-12-02 09:03:40 UTC  CROP  P13 P13_c01.jpg scan_box=420,928,971,1035 size=700x136
2026-12-02 09:03:41 UTC  CROP  P14 P14_c01.jpg scan_box=767,1029,1186,1146 size=700x195
2026-12-02 09:03:42 UTC  CROP  P15 P15_c01.jpg scan_box=472,1194,962,1281 size=700x124
2026-12-02 09:03:42 UTC  CROP  P16 P16_c01.jpg scan_box=1046,1177,1317,1277 size=700x258
2026-12-02 09:03:43 UTC  CROP  P17 P17_c01.jpg scan_box=303,1296,553,1387 size=700x255
2026-12-02 09:03:43 UTC  CROP  P18 P18_c01.jpg scan_box=585,1301,849,1366 size=700x172
2026-12-02 09:03:44 UTC  CROP  P21 P21_c01.jpg scan_box=297,1652,423,1714 size=700x344
2026-12-02 09:03:44 UTC  CROP  P22 P22_c01.jpg scan_box=698,1685,971,1791 size=700x272
2026-12-02 09:03:45 UTC  CROP  P23 P23_c01.jpg scan_box=688,1941,995,2035 size=700x214
2026-12-02 09:03:45 UTC  CROP  P24 P24_c01.jpg scan_box=1108,1894,1452,2004 size=700x224
2026-12-02 09:03:45 UTC  CROP  P25 P25_c01.jpg scan_box=959,2085,1344,2187 size=700x185
2026-12-02 09:03:46 UTC  CROP  P26 P26_c01.jpg scan_box=300,2192,625,2284 size=700x198
2026-12-02 09:03:46 UTC  CROP  P27 P27_c01.jpg scan_box=684,2209,973,2292 size=700x201
2026-12-02 09:03:47 UTC  CROP  P28 P28_c01.jpg scan_box=1308,2182,1633,2262 size=700x172
2026-12-02 09:03:47 UTC  CROP  P30 P30_c01.jpg scan_box=692,2285,905,2347 size=700x204
2026-12-02 09:03:48 UTC  CROP  P31 P31_c01.jpg scan_box=1364,2253,1572,2346 size=700x313
2026-12-02 09:05:04 UTC  CROP  P02 P02_c03.jpg scan_box=603,238,698,332 size=700x693
2026-12-02 09:05:04 UTC  CROP  P24 P24_c02.jpg scan_box=1166,1893,1640,2026 size=700x196 on=page.jpg
2026-12-02 09:05:05 UTC  CROP  P25 P25_c02.jpg scan_box=1218,2089,1355,2165 size=700x388
2026-12-02 09:05:05 UTC  CROP  P29 P29_c01.jpg scan_box=480,2280,593,2343 size=700x390
2026-12-02 09:06:01 UTC  READINGS  places=25 letters=49 seen_sha256=82c5ddcceb001346c3347dceac3ca15bc254e4bc4e0c5589340695a233f761b7
2026-12-02 09:08:00 UTC  APPLY  places=25 changed=3 page_sha256=39f1af50f801efe3b90788590cb3418ced2fa22f118ebdef95dbcdafe4d3778f answers_sha256=d0309e504bd61d65aabf9af1c743d740eaf68de77a37c300850c49c159a7c8fa unknown_commands=0
2026-12-02 09:08:01 UTC  DONE  all conditions hold
2026-12-02 09:22:02 UTC  DONE  all conditions hold
```
