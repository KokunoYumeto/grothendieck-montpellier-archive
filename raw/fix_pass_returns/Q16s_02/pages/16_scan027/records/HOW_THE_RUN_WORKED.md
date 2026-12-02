# How the run worked: Q16s_02_16_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q16s_02_16_027

Page: cote 16, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 15:55:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:50:25 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=32
2026-12-02 15:51:36 UTC  CROP  P01 P01_c01.jpg scan_box=580,123,776,207 size=700x300
2026-12-02 15:51:36 UTC  CROP  P02 P02_c01.jpg scan_box=1061,157,1300,216 size=700x173
2026-12-02 15:51:37 UTC  CROP  P03 P03_c01.jpg scan_box=796,287,1220,362 size=700x124
2026-12-02 15:51:37 UTC  CROP  P04 P04_c01.jpg scan_box=167,417,310,467 size=700x245
2026-12-02 15:51:37 UTC  CROP  P06 P06_c01.jpg scan_box=1187,489,1435,573 size=700x237
2026-12-02 15:51:37 UTC  CROP  P09 P09_c01.jpg scan_box=1076,594,1190,646 size=700x319
2026-12-02 15:51:37 UTC  CROP  P10 P10_c01.jpg scan_box=250,701,428,774 size=700x287
2026-12-02 15:51:37 UTC  CROP  P12 P12_c01.jpg scan_box=529,973,782,1084 size=700x307
2026-12-02 15:51:37 UTC  CROP  P13 P13_c01.jpg scan_box=918,948,1012,1035 size=700x648
2026-12-02 15:51:38 UTC  CROP  P14 P14_c01.jpg scan_box=1139,951,1423,1044 size=700x229
2026-12-02 15:51:38 UTC  CROP  P15 P15_c01.jpg scan_box=1507,938,1640,1027 size=700x468
2026-12-02 15:51:38 UTC  CROP  P16 P16_c01.jpg scan_box=784,1082,970,1170 size=700x331
2026-12-02 15:51:38 UTC  CROP  P32 P32_c01.jpg scan_box=1015,2078,1353,2166 size=700x182
2026-12-02 15:51:38 UTC  CROP  P33 P33_c01.jpg scan_box=1036,12,1531,75 size=700x89 on=G01
2026-12-02 15:52:37 UTC  READINGS  places=15 letters=21 seen_sha256=f07437e8bd00c26585c57217c5ba3dfd4a33d52dd8106a1d43d6e9a36365a2d8
2026-12-02 15:53:42 UTC  CROP  P32 P32_c02.jpg scan_box=998,2024,1288,2095 size=700x171
2026-12-02 15:53:42 UTC  CROP  P33 P33_c02.jpg scan_box=1126,14,1267,72 size=700x288 on=G01
2026-12-02 15:53:42 UTC  CROP  P33 P33_c03.jpg scan_box=1409,12,1507,67 size=700x393 on=G01
2026-12-02 15:53:42 UTC  CROP  X01 X01_c01.jpg scan_box=1096,507,1174,603 size=569x700 on=G01
2026-12-02 15:53:42 UTC  CROP  X02 X02_c01.jpg scan_box=711,347,841,407 size=700x323 on=G01
2026-12-02 15:55:47 UTC  APPLY  places=15 changed=9 page_sha256=b40ecb7e0701ce9c9c1f36887fe3b21f72cdfd688d56738d19dd2820589d7697 answers_sha256=53b5b5a7a0f97422f2507130630b2aeec394c76da9b80e2005d9b90dac203f2a unknown_commands=0
2026-12-02 15:55:47 UTC  DONE  all conditions hold
```
