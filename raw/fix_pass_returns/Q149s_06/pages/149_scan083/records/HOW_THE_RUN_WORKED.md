# How the run worked: Q149s_06_149_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_06_149_083

Page: cote 149, scan 83. Written by tools/done.py from out/progress.log, 2026-12-02 15:45:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:39:02 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=26
2026-12-02 15:40:35 UTC  CROP  P06 P06_c01.jpg scan_box=1176,587,1326,666 size=700x369
2026-12-02 15:40:35 UTC  CROP  P09 P09_c01.jpg scan_box=574,892,753,1018 size=700x493
2026-12-02 15:40:35 UTC  CROP  P10 P10_c01.jpg scan_box=291,1075,396,1156 size=700x540
2026-12-02 15:40:35 UTC  CROP  P11 P11_c01.jpg scan_box=784,1174,872,1239 size=700x517
2026-12-02 15:40:35 UTC  CROP  P12 P12_c01.jpg scan_box=842,1264,996,1364 size=700x455
2026-12-02 15:40:35 UTC  CROP  P13 P13_c01.jpg scan_box=1120,1501,1248,1615 size=700x623
2026-12-02 15:40:36 UTC  CROP  P14 P14_c01.jpg scan_box=1387,1501,1490,1592 size=700x618
2026-12-02 15:40:36 UTC  CROP  P15 P15_c01.jpg scan_box=1332,1650,1418,1730 size=700x651
2026-12-02 15:40:36 UTC  CROP  P16 P16_c01.jpg scan_box=312,1789,404,1895 size=608x700
2026-12-02 15:40:36 UTC  CROP  P17 P17_c01.jpg scan_box=445,1805,736,1881 size=700x183
2026-12-02 15:40:36 UTC  CROP  P18 P18_c01.jpg scan_box=938,1865,1018,1966 size=554x700
2026-12-02 15:40:37 UTC  CROP  P19 P19_c01.jpg scan_box=1401,1849,1490,1945 size=649x700
2026-12-02 15:40:37 UTC  CROP  P20 P20_c01.jpg scan_box=1330,1815,1663,1900 size=700x179
2026-12-02 15:40:37 UTC  CROP  P21 P21_c01.jpg scan_box=1394,1991,1483,2074 size=700x653
2026-12-02 15:40:37 UTC  CROP  P22 P22_c01.jpg scan_box=1488,2004,1663,2081 size=700x308
2026-12-02 15:40:37 UTC  CROP  P23 P23_c01.jpg scan_box=322,2138,438,2259 size=671x700
2026-12-02 15:40:37 UTC  CROP  P24 P24_c01.jpg scan_box=823,2087,968,2194 size=700x517
2026-12-02 15:40:38 UTC  CROP  P25 P25_c01.jpg scan_box=1063,2097,1394,2195 size=700x207
2026-12-02 15:40:38 UTC  CROP  P26 P26_c01.jpg scan_box=1370,2208,1666,2295 size=700x206
2026-12-02 15:40:38 UTC  CROP  P28 P28_c01.jpg scan_box=782,23,922,116 size=700x465 on=page.jpg
2026-12-02 15:42:32 UTC  READINGS  places=20 letters=39 seen_sha256=cff5d873c2879054a9343e6793402a84c7918b9480bbb10c4767a7d053055783
2026-12-02 15:43:52 UTC  CROP  P11 P11_c02.jpg scan_box=792,1157,1138,1237 size=700x162
2026-12-02 15:43:52 UTC  CROP  X01 X01_c01.jpg scan_box=297,1196,416,1263 size=700x394 on=G02
2026-12-02 15:45:37 UTC  APPLY  places=20 changed=7 page_sha256=3a5b6ea1a32e66c03f65f3fe200d8a5a6d432d56a3fbe028d7a3db33c78c1260 answers_sha256=0ba52c371de2d5051d5cd967aae23346ea8aa99c70f38926d2e8fc3d7a255dca unknown_commands=0
2026-12-02 15:45:37 UTC  DONE  all conditions hold
```
