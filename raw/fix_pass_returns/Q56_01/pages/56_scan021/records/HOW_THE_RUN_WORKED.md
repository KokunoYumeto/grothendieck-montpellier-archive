# How the run worked: Q56_01_56_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_01_56_021

Page: cote 56, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 10:19:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PLAIN | 3 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 10:00:46 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=23
2026-12-02 10:01:47 UTC  CROP  P01 P01_c01.jpg scan_box=664,109,683,131 size=605x700
2026-12-02 10:01:47 UTC  CROP  P02 P02_c01.jpg scan_box=338,150,402,235 size=527x700
2026-12-02 10:01:47 UTC  CROP  P03 P03_c01.jpg scan_box=887,150,953,235 size=544x700
2026-12-02 10:01:47 UTC  CROP  P04 P04_c01.jpg scan_box=629,359,886,438 size=700x215
2026-12-02 10:01:47 UTC  CROP  P05 P05_c01.jpg scan_box=552,504,837,566 size=700x152
2026-12-02 10:01:47 UTC  CROP  P05 P05_c02.jpg scan_box=991,507,1280,568 size=700x148
2026-12-02 10:01:48 UTC  CROP  P06 P06_c01.jpg scan_box=942,573,1284,636 size=700x129
2026-12-02 10:01:48 UTC  CROP  P07 P07_c01.jpg scan_box=262,642,421,703 size=700x269
2026-12-02 10:01:48 UTC  CROP  P09 P09_c01.jpg scan_box=475,802,737,868 size=700x176
2026-12-02 10:01:48 UTC  CROP  P10 P10_c01.jpg scan_box=1417,848,1670,937 size=700x246
2026-12-02 10:01:48 UTC  CROP  P11 P11_c01.jpg scan_box=260,1093,561,1147 size=700x126
2026-12-02 10:01:48 UTC  CROP  P12 P12_c01.jpg scan_box=261,1154,895,1224 size=700x77
2026-12-02 10:01:48 UTC  CROP  P13 P13_c01.jpg scan_box=1081,1157,1262,1224 size=700x259
2026-12-02 10:01:49 UTC  CROP  P16 P16_c01.jpg scan_box=651,1504,894,1597 size=700x268
2026-12-02 10:01:49 UTC  CROP  P17 P17_c01.jpg scan_box=981,1535,1163,1600 size=700x250
2026-12-02 10:01:49 UTC  CROP  P18 P18_c01.jpg scan_box=756,1679,822,1735 size=700x594
2026-12-02 10:01:49 UTC  CROP  P19 P19_c01.jpg scan_box=826,1684,1052,1749 size=700x201
2026-12-02 10:01:49 UTC  CROP  P20 P20_c01.jpg scan_box=1346,1673,1508,1737 size=700x277
2026-12-02 10:01:49 UTC  CROP  P21 P21_c01.jpg scan_box=908,1741,1131,1818 size=700x242
2026-12-02 10:01:49 UTC  CROP  P23 P23_c01.jpg scan_box=256,1887,393,1943 size=700x286
2026-12-02 10:02:02 UTC  CROP  P01 P01_c02.jpg scan_box=1597,11,1670,95 size=608x700 on=page.jpg
2026-12-02 10:03:36 UTC  READINGS  places=19 letters=37 seen_sha256=423e6f601cedd1da550befc4e8c59c2583b430b856dfb5ecf7b30f0990597516
2026-12-02 10:05:23 UTC  CROP  X01 X01_c01.jpg scan_box=262,725,477,796 size=700x231 on=G03
2026-12-02 10:05:23 UTC  CROP  X02 X02_c01.jpg scan_box=489,691,634,756 size=700x314 on=page.jpg
2026-12-02 10:05:23 UTC  CROP  X03 X03_c01.jpg scan_box=845,1440,1026,1517 size=700x298 on=G06
2026-12-02 10:05:23 UTC  CROP  X04 X04_c01.jpg scan_box=1090,1813,1339,1884 size=700x200 on=G07
2026-12-02 10:07:18 UTC  APPLY  places=19 changed=10 page_sha256=35f35b44599c512785640746c0df8aea9e09450bf2454dd3e8374d556119097b answers_sha256=fc00d682e2de6c58675fb7bc9f1dd4df1e31136fc73b27646e6728bffdb30dc7 unknown_commands=0
2026-12-02 10:07:18 UTC  DONE  all conditions hold
2026-12-02 10:19:07 UTC  DONE  all conditions hold
```
