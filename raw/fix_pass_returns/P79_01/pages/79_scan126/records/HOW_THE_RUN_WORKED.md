# How the run worked: P79_01_79_126

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_01_79_126

Page: cote 79, scan 126. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:08:19 UTC  PLACES  places=24 pictures=5 his=0 placed_by_map=29
2026-12-02 08:09:26 UTC  CROP  P01 P01_c01.jpg scan_box=896,161,964,236 size=635x700
2026-12-02 08:09:26 UTC  CROP  P02 P02_c01.jpg scan_box=1144,173,1192,230 size=589x700
2026-12-02 08:09:26 UTC  CROP  P03 P03_c01.jpg scan_box=1608,160,1673,240 size=569x700
2026-12-02 08:09:26 UTC  CROP  P04 P04_c01.jpg scan_box=544,249,779,324 size=700x223
2026-12-02 08:09:26 UTC  CROP  P05 P05_c01.jpg scan_box=886,250,990,317 size=700x451
2026-12-02 08:09:26 UTC  CROP  P06 P06_c01.jpg scan_box=329,538,453,620 size=700x463
2026-12-02 08:09:27 UTC  CROP  P07 P07_c01.jpg scan_box=312,691,543,806 size=700x348
2026-12-02 08:09:27 UTC  CROP  P08 P08_c01.jpg scan_box=715,647,1130,789 size=700x240
2026-12-02 08:09:27 UTC  CROP  P09 P09_c01.jpg scan_box=1297,759,1529,847 size=700x266
2026-12-02 08:09:27 UTC  CROP  P10 P10_c01.jpg scan_box=288,945,499,1098 size=700x508
2026-12-02 08:09:27 UTC  CROP  P11 P11_c01.jpg scan_box=1083,1024,1222,1116 size=700x463
2026-12-02 08:09:27 UTC  CROP  P12 P12_c01.jpg scan_box=1493,1116,1666,1181 size=700x263
2026-12-02 08:09:27 UTC  CROP  P13 P13_c01.jpg scan_box=555,1212,773,1347 size=700x433
2026-12-02 08:09:28 UTC  CROP  P14 P14_c01.jpg scan_box=1454,1194,1647,1269 size=700x272
2026-12-02 08:09:28 UTC  CROP  P15 P15_c01.jpg scan_box=1006,1404,1198,1496 size=700x335
2026-12-02 08:09:28 UTC  CROP  P18 P18_c01.jpg scan_box=1325,1509,1388,1577 size=649x700
2026-12-02 08:09:28 UTC  CROP  P20 P20_c01.jpg scan_box=570,1651,939,1744 size=700x176
2026-12-02 08:09:28 UTC  CROP  P21 P21_c01.jpg scan_box=292,1916,443,2023 size=700x496
2026-12-02 08:09:29 UTC  CROP  P25 P25_c01.jpg scan_box=568,2085,701,2204 size=700x626
2026-12-02 08:09:29 UTC  CROP  P26 P26_c01.jpg scan_box=700,2067,1015,2174 size=700x238
2026-12-02 08:09:29 UTC  CROP  P27 P27_c01.jpg scan_box=935,2102,1259,2178 size=700x164
2026-12-02 08:09:29 UTC  CROP  P28 P28_c01.jpg scan_box=864,2200,941,2275 size=700x682
2026-12-02 08:09:29 UTC  CROP  P29 P29_c01.jpg scan_box=1121,2192,1346,2255 size=700x196
2026-12-02 08:17:19 UTC  READINGS  places=24 letters=47 seen_sha256=ad3fa1f8e085e92a408de733fe0af44b2a7b1505be2644eb7e4045a823680761
2026-12-02 08:18:27 UTC  CROP  P03 P03_c02.jpg scan_box=324,263,486,339 size=700x328
2026-12-02 08:18:27 UTC  CROP  X01 X01_c01.jpg scan_box=1163,488,1484,576 size=700x192 on=G02
2026-12-02 08:20:46 UTC  APPLY  places=24 changed=9 page_sha256=163830998af49404a458c66c35d930a493c31c4096c05ca76873f27348622ab0 answers_sha256=c8c036b3041362b2859d543e30b244f75828421fdac7248b794d2ae43118aea9 unknown_commands=0
2026-12-02 08:20:47 UTC  DONE  all conditions hold
2026-12-02 08:32:06 UTC  DONE  all conditions hold
```
