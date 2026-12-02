# How the run worked: Q53s_02_53_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q53s_02_53_014

Page: cote 53, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 15:51:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 12 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 10 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:43:20 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=40
2026-12-02 15:44:37 UTC  CROP  P02 P02_c01.jpg scan_box=255,241,313,307 size=615x700
2026-12-02 15:44:38 UTC  CROP  P06 P06_c01.jpg scan_box=294,376,354,441 size=646x700
2026-12-02 15:44:38 UTC  CROP  P08 P08_c01.jpg scan_box=243,744,333,819 size=700x583
2026-12-02 15:44:38 UTC  CROP  P11 P11_c01.jpg scan_box=1320,848,1712,992 size=700x257
2026-12-02 15:44:38 UTC  CROP  P17 P17_c01.jpg scan_box=268,1135,577,1193 size=700x131
2026-12-02 15:44:38 UTC  CROP  P18 P18_c01.jpg scan_box=620,1136,769,1187 size=700x240
2026-12-02 15:44:38 UTC  CROP  P21 P21_c01.jpg scan_box=610,1185,829,1263 size=700x249
2026-12-02 15:44:39 UTC  CROP  P23 P23_c01.jpg scan_box=319,1266,598,1344 size=700x196
2026-12-02 15:44:39 UTC  CROP  P24 P24_c01.jpg scan_box=989,1277,1096,1335 size=700x379
2026-12-02 15:44:39 UTC  CROP  P25 P25_c01.jpg scan_box=316,1340,704,1409 size=700x124
2026-12-02 15:44:39 UTC  CROP  P27 P27_c01.jpg scan_box=975,1406,1090,1460 size=700x329
2026-12-02 15:44:39 UTC  CROP  P28 P28_c01.jpg scan_box=1563,1385,1655,1467 size=700x624
2026-12-02 15:44:39 UTC  CROP  P29 P29_c01.jpg scan_box=998,1480,1609,1543 size=700x72
2026-12-02 15:44:40 UTC  CROP  P30 P30_c01.jpg scan_box=1195,1591,1422,1644 size=700x163
2026-12-02 15:44:40 UTC  CROP  P35 P35_c01.jpg scan_box=521,2004,629,2083 size=700x512
2026-12-02 15:44:40 UTC  CROP  P36 P36_c01.jpg scan_box=1000,2004,1237,2078 size=700x219
2026-12-02 15:44:40 UTC  CROP  P37 P37_c01.jpg scan_box=1465,2020,1646,2082 size=700x240
2026-12-02 15:44:40 UTC  CROP  P38 P38_c01.jpg scan_box=400,2088,548,2157 size=700x326
2026-12-02 15:44:41 UTC  CROP  P39 P39_c01.jpg scan_box=730,2085,941,2157 size=700x239
2026-12-02 15:44:41 UTC  CROP  P40 P40_c01.jpg scan_box=1287,2089,1365,2149 size=700x538
2026-12-02 15:44:41 UTC  CROP  X01 X01_c01.jpg scan_box=389,1201,570,1268 size=700x259 on=G03
2026-12-02 15:46:38 UTC  CROP  P29 P29_c02.jpg scan_box=942,1483,1120,1540 size=700x224
2026-12-02 15:47:30 UTC  READINGS  places=20 letters=26 seen_sha256=eb2d93eb0c5a278a5b0efe1fc597780f9ffe92c8678cb70c1aa9f0f7598a58a4
2026-12-02 15:51:01 UTC  APPLY  places=20 changed=17 page_sha256=7f3610a7e154fa56a4dd06b906dedf493a68d8e73699ae979772550e8a7c7b3f answers_sha256=401fd83e2e0c308d4390d0afbeb74b150cc5c5b3377d9bc6d0d9bfcafa55c30e unknown_commands=0
2026-12-02 15:51:01 UTC  DONE  all conditions hold
```
