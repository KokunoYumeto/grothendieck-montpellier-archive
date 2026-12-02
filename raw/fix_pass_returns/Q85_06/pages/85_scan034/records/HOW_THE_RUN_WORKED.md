# How the run worked: Q85_06_85_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_06_85_034

Page: cote 85, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 09:26:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:57:53 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=17
2026-12-02 08:59:04 UTC  CROP  P01 P01_c01.jpg scan_box=175,63,667,152 size=700x127
2026-12-02 08:59:04 UTC  CROP  P02 P02_c01.jpg scan_box=870,91,1200,168 size=700x163
2026-12-02 08:59:05 UTC  CROP  P03 P03_c01.jpg scan_box=791,281,1087,389 size=700x255
2026-12-02 08:59:05 UTC  CROP  P04 P04_c01.jpg scan_box=918,355,1073,462 size=700x483
2026-12-02 08:59:05 UTC  CROP  P05 P05_c01.jpg scan_box=178,574,473,674 size=700x237
2026-12-02 08:59:05 UTC  CROP  P06 P06_c01.jpg scan_box=636,596,864,688 size=700x282
2026-12-02 08:59:05 UTC  CROP  P08 P08_c01.jpg scan_box=1269,641,1578,719 size=700x177
2026-12-02 08:59:05 UTC  CROP  P09 P09_c01.jpg scan_box=32,667,310,970 size=642x700
2026-12-02 08:59:06 UTC  CROP  P10 P10_c01.jpg scan_box=339,736,1101,831 size=700x87
2026-12-02 08:59:06 UTC  CROP  P11 P11_c01.jpg scan_box=457,900,1051,996 size=700x113
2026-12-02 08:59:06 UTC  CROP  P11 P11_c02.jpg scan_box=507,1002,1207,1090 size=700x88
2026-12-02 08:59:06 UTC  CROP  P12 P12_c01.jpg scan_box=993,1204,1391,1311 size=700x188
2026-12-02 08:59:06 UTC  CROP  P13 P13_c01.jpg scan_box=593,1283,1290,1368 size=700x85
2026-12-02 08:59:06 UTC  CROP  P13 P13_c02.jpg scan_box=1022,1370,1504,1492 size=700x177
2026-12-02 08:59:07 UTC  CROP  P14 P14_c01.jpg scan_box=527,1478,1010,1650 size=700x249
2026-12-02 08:59:07 UTC  CROP  P14 P14_c02.jpg scan_box=1112,1505,1659,1686 size=700x232
2026-12-02 08:59:07 UTC  CROP  P15 P15_c01.jpg scan_box=71,1454,255,1637 size=700x696
2026-12-02 08:59:07 UTC  CROP  P16 P16_c01.jpg scan_box=256,1677,874,1766 size=700x101
2026-12-02 08:59:07 UTC  CROP  P17 P17_c01.jpg scan_box=1022,1761,1495,1845 size=700x124
2026-12-02 08:59:07 UTC  CROP  P17 P17_c02.jpg scan_box=313,1836,883,1926 size=700x111
2026-12-02 08:59:08 UTC  CROP  P18 P18_c01.jpg scan_box=585,2073,900,2173 size=700x222
2026-12-02 08:59:08 UTC  CROP  P18 P18_c02.jpg scan_box=1439,2070,1667,2329 size=616x700
2026-12-02 08:59:08 UTC  CROP  P19 P19_c01.jpg scan_box=3,606,307,1037 size=494x700
2026-12-02 09:01:09 UTC  READINGS  places=18 letters=35 seen_sha256=20f2c6f66e4157ce357cb062f762a6580e9b385ded4264099f625bbfa4fe90df
2026-12-02 09:07:16 UTC  APPLY  places=18 changed=8 page_sha256=de039ec8d711e357b1eb41695df6d9a7bd3fe90703268eb35d9fa0f4c0c82f19 answers_sha256=9e92ca7552e62d2a566646f3dd8ea6b309d5bbb0fb3c908a258cddd03ca81b1f unknown_commands=0
2026-12-02 09:07:16 UTC  DONE  all conditions hold
2026-12-02 09:25:54 UTC  DONE  all conditions hold
2026-12-02 09:26:19 UTC  DONE  all conditions hold
```
