# How the run worked: Q14_11_14_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_11_14_033

Page: cote 14, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 12:39:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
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
| INK | 4 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:09:27 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=22
2026-12-02 12:11:29 UTC  CROP  P01 P01_c01.jpg scan_box=605,21,962,67 size=700x90
2026-12-02 12:11:30 UTC  CROP  P03 P03_c01.jpg scan_box=555,245,776,330 size=700x269
2026-12-02 12:11:30 UTC  CROP  P06 P06_c01.jpg scan_box=564,434,854,528 size=700x227
2026-12-02 12:11:30 UTC  CROP  P07 P07_c01.jpg scan_box=718,694,1184,775 size=700x122
2026-12-02 12:11:30 UTC  CROP  P08 P08_c01.jpg scan_box=1095,925,1209,1000 size=700x461
2026-12-02 12:11:31 UTC  CROP  P09 P09_c01.jpg scan_box=263,1052,483,1136 size=700x267
2026-12-02 12:11:31 UTC  CROP  P10 P10_c01.jpg scan_box=1355,992,1647,1066 size=700x177
2026-12-02 12:11:31 UTC  CROP  P11 P11_c01.jpg scan_box=536,1302,856,1399 size=700x212
2026-12-02 12:11:31 UTC  CROP  P12 P12_c01.jpg scan_box=239,1494,1027,1569 size=700x67
2026-12-02 12:11:32 UTC  CROP  P13 P13_c01.jpg scan_box=915,1568,1252,1656 size=700x183
2026-12-02 12:11:32 UTC  CROP  P15 P15_c01.jpg scan_box=734,1652,843,1715 size=700x405
2026-12-02 12:11:32 UTC  CROP  P17 P17_c01.jpg scan_box=1185,1705,1265,1770 size=700x569
2026-12-02 12:11:32 UTC  CROP  P18 P18_c01.jpg scan_box=1541,1690,1632,1747 size=700x438
2026-12-02 12:11:32 UTC  CROP  P20 P20_c01.jpg scan_box=976,1852,1242,1925 size=700x192
2026-12-02 12:11:33 UTC  CROP  P21 P21_c01.jpg scan_box=286,1958,549,2069 size=700x295
2026-12-02 12:11:33 UTC  CROP  P22 P22_c01.jpg scan_box=818,1958,1051,2039 size=700x243
2026-12-02 12:12:53 UTC  READINGS  places=19 letters=38 seen_sha256=e51d98085207a0b573a94f5284aa8d0d6e7becf5bf88e8f35d9c64233c724b17
2026-12-02 12:13:45 UTC  CROP  P04 P04_c01.jpg scan_box=230,342,384,404 size=700x282
2026-12-02 12:13:46 UTC  CROP  P10 P10_c02.jpg scan_box=756,1129,875,1194 size=700x382 on=G03
2026-12-02 12:13:46 UTC  CROP  P11 P11_c02.jpg scan_box=436,1315,516,1402 size=644x700
2026-12-02 12:13:46 UTC  CROP  X01 X01_c01.jpg scan_box=1326,428,1451,497 size=700x386 on=G01
2026-12-02 12:15:24 UTC  APPLY  places=19 changed=14 page_sha256=3da480b1b49e75a3470aec87522fb9030df719ead232998ddd36ba354061ddb7 answers_sha256=eb8f1f018da395d1ae43975e2c2f644d0e2eb3556002b6101f26922656294f28 unknown_commands=0
2026-12-02 12:15:24 UTC  DONE  all conditions hold
2026-12-02 12:38:33 UTC  DONE  all conditions hold
2026-12-02 12:39:42 UTC  DONE  all conditions hold
```
