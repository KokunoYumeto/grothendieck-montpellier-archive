# How the run worked: P83_02_83_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P83_02_83_019

Page: cote 83, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 08:37:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 15 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 14 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:23:10 UTC  PLACES  places=21 pictures=9 his=0 placed_by_map=18
2026-12-02 08:25:44 UTC  CROP  P03 P03_c01.jpg scan_box=440,230,713,310 size=700x205
2026-12-02 08:25:44 UTC  CROP  P03 P03_c02.jpg scan_box=841,206,1059,283 size=700x247
2026-12-02 08:25:44 UTC  CROP  P04 P04_c01.jpg scan_box=582,279,738,353 size=700x332
2026-12-02 08:25:45 UTC  CROP  P04 P04_c02.jpg scan_box=841,254,1207,353 size=700x189
2026-12-02 08:25:45 UTC  CROP  P05 P05_c01.jpg scan_box=582,319,843,402 size=700x223
2026-12-02 08:25:45 UTC  CROP  P05 P05_c02.jpg scan_box=886,362,1263,460 size=700x182
2026-12-02 08:25:45 UTC  CROP  P07 P07_c01.jpg scan_box=204,524,530,600 size=700x163
2026-12-02 08:25:45 UTC  CROP  P08 P08_c01.jpg scan_box=686,527,1155,595 size=700x101
2026-12-02 08:25:45 UTC  CROP  P09 P09_c01.jpg scan_box=747,580,1255,713 size=700x183
2026-12-02 08:25:45 UTC  CROP  P10 P10_c01.jpg scan_box=746,688,1036,883 size=700x471 on=G03
2026-12-02 08:25:46 UTC  CROP  P11 P11_c01.jpg scan_box=707,875,1119,974 size=700x168
2026-12-02 08:25:46 UTC  CROP  P12 P12_c01.jpg scan_box=743,957,1176,1103 size=700x236
2026-12-02 08:25:46 UTC  CROP  P13 P13_c01.jpg scan_box=745,1076,1241,1227 size=700x213
2026-12-02 08:25:46 UTC  CROP  P14 P14_c01.jpg scan_box=822,1304,1185,1406 size=700x197 on=G04
2026-12-02 08:25:46 UTC  CROP  P15 P15_c01.jpg scan_box=821,1538,1076,1636 size=700x269
2026-12-02 08:25:46 UTC  CROP  P15 P15_c02.jpg scan_box=1100,1531,1364,1627 size=700x255
2026-12-02 08:25:46 UTC  CROP  P16 P16_c01.jpg scan_box=838,1622,1165,1694 size=700x154
2026-12-02 08:25:47 UTC  CROP  P16 P16_c02.jpg scan_box=836,1762,1261,1887 size=700x206
2026-12-02 08:25:47 UTC  CROP  P17 P17_c01.jpg scan_box=872,1991,1196,2065 size=700x160
2026-12-02 08:25:47 UTC  CROP  P17 P17_c02.jpg scan_box=1124,2052,1325,2113 size=700x212
2026-12-02 08:25:47 UTC  CROP  P18 P18_c01.jpg scan_box=881,2203,1134,2271 size=700x188
2026-12-02 08:25:47 UTC  CROP  P18 P18_c02.jpg scan_box=897,2313,1382,2367 size=700x78
2026-12-02 08:25:47 UTC  CROP  P19 P19_c01.jpg scan_box=20,60,205,313 size=512x700
2026-12-02 08:25:47 UTC  CROP  P20 P20_c01.jpg scan_box=1210,43,1630,200 size=700x262 on=G01
2026-12-02 08:25:48 UTC  CROP  P21 P21_c01.jpg scan_box=1301,517,1675,750 size=700x436 on=G02
2026-12-02 08:25:48 UTC  CROP  P23 P23_c01.jpg scan_box=173,734,553,946 size=700x391 on=M01
2026-12-02 08:25:48 UTC  CROP  P23 P23_c02.jpg scan_box=179,882,587,1039 size=700x269 on=M01
2026-12-02 08:25:48 UTC  CROP  P27 P27_c01.jpg scan_box=1256,915,1663,1110 size=700x335 on=G03
2026-12-02 08:25:48 UTC  CROP  P20 P20_c02.jpg scan_box=1187,249,1506,337 size=700x193 on=G01
2026-12-02 08:28:10 UTC  READINGS  places=21 letters=40 seen_sha256=ec32ca30ccd0a6d92f45cb1b6833e7fac9c0c28c3ab9ee77fb356afaed2e1dcc
2026-12-02 08:30:04 UTC  CROP  P04 P04_c03.jpg scan_box=593,272,935,383 size=700x227
2026-12-02 08:35:35 UTC  APPLY  places=21 changed=9 page_sha256=9e583faf11262b8d910a86ff19095e226cb15d680234ce1ee2c20b1049e61423 answers_sha256=42087fc986b98e7b06010f7e636fb8a2069cfc1eae03348ac70913155d5c6214 unknown_commands=0
2026-12-02 08:35:35 UTC  DONE  all conditions hold
2026-12-02 08:37:26 UTC  APPLY  places=21 changed=10 page_sha256=36d7f8779fade68af8fc195994f60eef57bfe6ac528abe096df3bc000f9a4ded answers_sha256=67935aa555624cd3b8a2db4b9b3a6a2369549c2dbfb1d3eeae0fea2cd328ed70 unknown_commands=0
2026-12-02 08:37:26 UTC  DONE  all conditions hold
```
