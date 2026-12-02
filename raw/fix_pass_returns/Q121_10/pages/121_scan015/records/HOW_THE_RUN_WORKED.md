# How the run worked: Q121_10_121_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_10_121_015

Page: cote 121, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 6 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 16 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:19:47 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=28
2026-12-02 09:20:40 UTC  CROP  P01 P01_c01.jpg scan_box=311,28,387,124 size=554x700
2026-12-02 09:20:40 UTC  CROP  P03 P03_c01.jpg scan_box=1124,133,1346,213 size=700x252
2026-12-02 09:20:41 UTC  CROP  P04 P04_c01.jpg scan_box=905,467,1097,548 size=700x295
2026-12-02 09:20:41 UTC  CROP  P06 P06_c01.jpg scan_box=1005,574,1257,671 size=700x269
2026-12-02 09:20:41 UTC  CROP  P07 P07_c01.jpg scan_box=568,776,1221,896 size=700x129
2026-12-02 09:20:41 UTC  CROP  P08 P08_c01.jpg scan_box=347,940,959,1053 size=700x129
2026-12-02 09:20:41 UTC  CROP  P09 P09_c01.jpg scan_box=261,1052,402,1153 size=700x501
2026-12-02 09:20:41 UTC  CROP  P09 P09_c02.jpg scan_box=407,1052,570,1182 size=700x558
2026-12-02 09:20:41 UTC  CROP  P11 P11_c01.jpg scan_box=1125,1264,1390,1368 size=700x275
2026-12-02 09:20:42 UTC  CROP  P12 P12_c01.jpg scan_box=273,1384,637,1490 size=700x204
2026-12-02 09:20:42 UTC  CROP  P14 P14_c01.jpg scan_box=1443,1364,1602,1457 size=700x409
2026-12-02 09:20:42 UTC  CROP  P15 P15_c01.jpg scan_box=569,1493,798,1573 size=700x245
2026-12-02 09:20:42 UTC  CROP  P16 P16_c01.jpg scan_box=713,1605,1041,1680 size=700x160
2026-12-02 09:20:42 UTC  CROP  P17 P17_c01.jpg scan_box=665,1668,1190,1786 size=700x157
2026-12-02 09:20:42 UTC  CROP  P18 P18_c01.jpg scan_box=627,1772,1177,1886 size=700x145
2026-12-02 09:20:43 UTC  CROP  P20 P20_c01.jpg scan_box=318,1922,537,1985 size=700x201
2026-12-02 09:20:43 UTC  CROP  P25 P25_c01.jpg scan_box=335,2125,1200,2198 size=700x59
2026-12-02 09:20:43 UTC  CROP  P26 P26_c01.jpg scan_box=317,2258,436,2324 size=700x388
2026-12-02 09:20:43 UTC  CROP  P27 P27_c01.jpg scan_box=436,2245,619,2328 size=700x317
2026-12-02 09:20:43 UTC  CROP  P28 P28_c01.jpg scan_box=1048,2219,1301,2303 size=700x232
2026-12-02 09:20:43 UTC  CROP  P28 P28_c02.jpg scan_box=1254,2234,1608,2354 size=700x237
2026-12-02 09:20:44 UTC  CROP  P29 P29_c01.jpg scan_box=15,19,255,462 size=379x700 on=page.jpg
2026-12-02 09:22:55 UTC  READINGS  places=21 letters=42 seen_sha256=5d48b79f5585afb7e45e804b788b689771f17764aadd11827bdbfc2aaa23be03
2026-12-02 09:24:04 UTC  CROP  P24 P24_c01.jpg scan_box=784,2004,1318,2129 size=700x164 on=G05
2026-12-02 09:24:04 UTC  CROP  X01 X01_c01.jpg scan_box=814,2063,1156,2144 size=700x166 on=G06
2026-12-02 09:25:28 UTC  APPLY  places=21 changed=6 page_sha256=a1d2fae6ca9a6ea456fd696bcabf68585abedb4c0523815c5983b7c982530dd6 answers_sha256=bf321263668b7a0e9575f027e6af19ad4a11c38f5df66d78cb825f8b27de18e4 unknown_commands=0
2026-12-02 09:25:28 UTC  DONE  all conditions hold
2026-12-02 09:34:41 UTC  APPLY  places=21 changed=5 page_sha256=3e1f81f201b0c26753b1dc8d827f272de7e46e692393af927f150f78b553b90a answers_sha256=54a9b997541adcc464f7c927ddb017fa0d875da562c3b2ef101d9551d6b99d19 unknown_commands=0
2026-12-02 09:34:41 UTC  DONE  all conditions hold
2026-12-02 09:39:28 UTC  APPLY  places=21 changed=5 page_sha256=3e1f81f201b0c26753b1dc8d827f272de7e46e692393af927f150f78b553b90a answers_sha256=a30d21bf429b173ba68607d28408f5b7fce0285a3336b604d1ef4ddd09016e64 unknown_commands=0
2026-12-02 09:39:28 UTC  DONE  all conditions hold
2026-12-02 09:49:08 UTC  DONE  all conditions hold
```
