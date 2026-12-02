# How the run worked: Q14_15_14_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_15_14_111

Page: cote 14, scan 111. Written by tools/done.py from out/progress.log, 2026-12-02 12:58:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:43:38 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=14
2026-12-02 12:44:33 UTC  CROP  P01 P01_c01.jpg scan_box=370,17,612,143 size=700x364
2026-12-02 12:44:33 UTC  CROP  P03 P03_c01.jpg scan_box=929,192,1052,251 size=700x336
2026-12-02 12:44:34 UTC  CROP  P04 P04_c01.jpg scan_box=307,280,486,477 size=636x700
2026-12-02 12:44:34 UTC  CROP  P04 P04_c02.jpg scan_box=1517,283,1667,560 size=379x700
2026-12-02 12:44:34 UTC  CROP  P05 P05_c01.jpg scan_box=182,563,590,651 size=700x151
2026-12-02 12:44:34 UTC  CROP  P06 P06_c01.jpg scan_box=696,530,1167,770 size=700x357
2026-12-02 12:44:34 UTC  CROP  P07 P07_c01.jpg scan_box=317,737,383,816 size=585x700
2026-12-02 12:44:35 UTC  CROP  P08 P08_c01.jpg scan_box=260,1107,441,1165 size=700x224
2026-12-02 12:44:35 UTC  CROP  P09 P09_c01.jpg scan_box=540,1096,991,1175 size=700x123
2026-12-02 12:44:35 UTC  CROP  P09 P09_c02.jpg scan_box=606,1193,1015,1348 size=700x265
2026-12-02 12:44:35 UTC  CROP  P10 P10_c01.jpg scan_box=107,1363,283,1426 size=700x251
2026-12-02 12:44:36 UTC  CROP  P11 P11_c01.jpg scan_box=406,1359,575,1437 size=700x323
2026-12-02 12:44:36 UTC  CROP  P12 P12_c01.jpg scan_box=326,1450,499,1517 size=700x271
2026-12-02 12:44:36 UTC  CROP  P13 P13_c01.jpg scan_box=580,1426,1046,1520 size=700x141
2026-12-02 12:44:36 UTC  CROP  P14 P14_c01.jpg scan_box=214,1582,743,1665 size=700x110
2026-12-02 12:44:36 UTC  CROP  P15 P15_c01.jpg scan_box=734,1656,1291,1786 size=700x163 on=page.jpg
2026-12-02 12:44:37 UTC  CROP  P16 P16_c01.jpg scan_box=663,1979,1052,2059 size=700x144
2026-12-02 12:44:37 UTC  CROP  P16 P16_c02.jpg scan_box=666,2052,1047,2116 size=700x118
2026-12-02 12:45:24 UTC  CROP  P13 P13_c02.jpg scan_box=848,1433,949,1510 size=700x534
2026-12-02 12:45:25 UTC  CROP  P16 P16_c03.jpg scan_box=893,1990,981,2058 size=700x541
2026-12-02 12:46:55 UTC  READINGS  places=15 letters=30 seen_sha256=4cd347c976fbf0d1c265b08b7690ccc510b69beaca484e30fe3bc04e1052d4af
2026-12-02 12:48:38 UTC  CROP  X01 X01_c01.jpg scan_box=938,195,1042,252 size=700x384 on=G01
2026-12-02 12:50:16 UTC  APPLY  places=15 changed=5 page_sha256=170d0d4f2c4e7e0edad814967c81b4301017bcf04d31759c380c0dee435f72b2 answers_sha256=ba5c4797de3cccfc9dc6143b0f6c5dec91b14165979f050b865a7f4810e8b43f unknown_commands=0
2026-12-02 12:50:17 UTC  DONE  all conditions hold
2026-12-02 12:56:37 UTC  DONE  all conditions hold
2026-12-02 12:58:56 UTC  DONE  all conditions hold
```
