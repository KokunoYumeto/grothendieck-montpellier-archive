# How the run worked: P79_17_79_205

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_17_79_205

Page: cote 79, scan 205. Written by tools/done.py from out/progress.log, 2026-12-02 08:24:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:19:41 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=19
2026-12-02 08:20:39 UTC  CROP  P02 P02_c01.jpg scan_box=1064,102,1323,154 size=700x141
2026-12-02 08:20:40 UTC  CROP  P03 P03_c01.jpg scan_box=780,215,973,285 size=700x254
2026-12-02 08:20:40 UTC  CROP  P05 P05_c01.jpg scan_box=926,410,1117,473 size=700x231
2026-12-02 08:20:40 UTC  CROP  P05 P05_c02.jpg scan_box=1156,313,1492,466 size=700x319
2026-12-02 08:20:41 UTC  CROP  P06 P06_c01.jpg scan_box=897,493,1264,574 size=700x154
2026-12-02 08:20:41 UTC  CROP  P07 P07_c01.jpg scan_box=568,701,967,783 size=700x144
2026-12-02 08:20:41 UTC  CROP  P08 P08_c01.jpg scan_box=1318,827,1405,899 size=700x579
2026-12-02 08:20:41 UTC  CROP  P09 P09_c01.jpg scan_box=855,918,1012,1047 size=700x575
2026-12-02 08:20:41 UTC  CROP  P09 P09_c02.jpg scan_box=1027,894,1414,1015 size=700x219
2026-12-02 08:20:42 UTC  CROP  P10 P10_c01.jpg scan_box=492,1161,852,1275 size=700x222
2026-12-02 08:20:42 UTC  CROP  P10 P10_c02.jpg scan_box=1287,1190,1545,1272 size=700x222
2026-12-02 08:20:42 UTC  CROP  P11 P11_c01.jpg scan_box=540,1340,863,1447 size=700x232
2026-12-02 08:20:42 UTC  CROP  P12 P12_c01.jpg scan_box=893,1374,1314,1494 size=700x200
2026-12-02 08:20:43 UTC  CROP  P13 P13_c01.jpg scan_box=638,1619,838,1724 size=700x368
2026-12-02 08:20:43 UTC  CROP  P13 P13_c02.jpg scan_box=997,1559,1336,1666 size=700x221
2026-12-02 08:20:43 UTC  CROP  P13 P13_c03.jpg scan_box=1397,1520,1661,1658 size=700x366
2026-12-02 08:20:43 UTC  CROP  P14 P14_c01.jpg scan_box=265,1701,947,1818 size=700x120
2026-12-02 08:20:44 UTC  CROP  P16 P16_c01.jpg scan_box=437,1815,622,1918 size=700x390
2026-12-02 08:20:44 UTC  CROP  P17 P17_c01.jpg scan_box=237,1889,919,2019 size=700x133
2026-12-02 08:20:44 UTC  CROP  P17 P17_c02.jpg scan_box=891,1863,1558,2026 size=700x171
2026-12-02 08:20:44 UTC  CROP  P17 P17_c03.jpg scan_box=491,2044,937,2197 size=700x240
2026-12-02 08:20:44 UTC  CROP  P18 P18_c01.jpg scan_box=753,2173,917,2265 size=700x393
2026-12-02 08:20:44 UTC  CROP  P19 P19_c01.jpg scan_box=1361,2129,1619,2252 size=700x334
2026-12-02 08:20:45 UTC  CROP  P20 P20_c01.jpg scan_box=69,1611,378,1831 size=700x498
2026-12-02 08:21:53 UTC  READINGS  places=17 letters=34 seen_sha256=d5df9439b295b91b0d829dc888e635ba76ad7894e3809216fac2b8b19f1adab6
2026-12-02 08:24:14 UTC  APPLY  places=17 changed=8 page_sha256=6c85145360931c5d64a0cb9e602896af81334fe7ca462aa47505c9ec1abb8f2e answers_sha256=b971210b54cb9116dc90e1e26d273c829681e601a2ca9a1e5777986b6b56690c unknown_commands=0
2026-12-02 08:24:14 UTC  DONE  all conditions hold
```
