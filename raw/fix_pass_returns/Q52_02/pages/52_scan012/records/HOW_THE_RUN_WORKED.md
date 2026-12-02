# How the run worked: Q52_02_52_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q52_02_52_012

Page: cote 52, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 14 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:36:46 UTC  PLACES  places=24 pictures=8 his=0 placed_by_map=34
2026-12-02 09:38:46 UTC  CROP  P01 P01_c01.jpg scan_box=270,9,392,71 size=700x356
2026-12-02 09:38:46 UTC  CROP  P02 P02_c01.jpg scan_box=526,15,600,73 size=700x549
2026-12-02 09:38:46 UTC  CROP  P03 P03_c01.jpg scan_box=856,13,934,72 size=700x529
2026-12-02 09:38:46 UTC  CROP  P05 P05_c01.jpg scan_box=1207,97,1312,164 size=700x447
2026-12-02 09:38:46 UTC  CROP  P10 P10_c01.jpg scan_box=1401,521,1513,583 size=700x388
2026-12-02 09:38:47 UTC  CROP  P14 P14_c01.jpg scan_box=1355,699,1576,783 size=700x266
2026-12-02 09:38:47 UTC  CROP  P15 P15_c01.jpg scan_box=334,822,741,929 size=700x184
2026-12-02 09:38:47 UTC  CROP  P16 P16_c01.jpg scan_box=1127,798,1472,889 size=700x185
2026-12-02 09:38:47 UTC  CROP  P17 P17_c01.jpg scan_box=979,928,1051,990 size=700x603
2026-12-02 09:38:47 UTC  CROP  P18 P18_c01.jpg scan_box=895,1019,1105,1075 size=700x187
2026-12-02 09:38:47 UTC  CROP  P19 P19_c01.jpg scan_box=1014,1216,1194,1276 size=700x233
2026-12-02 09:38:48 UTC  CROP  P20 P20_c01.jpg scan_box=399,1385,497,1456 size=700x507
2026-12-02 09:38:48 UTC  CROP  P21 P21_c01.jpg scan_box=1550,1279,1605,1385 size=363x700
2026-12-02 09:38:48 UTC  CROP  P22 P22_c01.jpg scan_box=924,1391,1081,1460 size=700x308
2026-12-02 09:38:48 UTC  CROP  P23 P23_c01.jpg scan_box=1117,1384,1264,1451 size=700x319
2026-12-02 09:38:48 UTC  CROP  P24 P24_c01.jpg scan_box=413,1586,926,1667 size=700x111
2026-12-02 09:38:49 UTC  CROP  P26 P26_c01.jpg scan_box=1050,1637,1165,1744 size=700x651
2026-12-02 09:38:49 UTC  CROP  P29 P29_c01.jpg scan_box=377,1859,747,1964 size=700x199
2026-12-02 09:38:49 UTC  CROP  P30 P30_c01.jpg scan_box=929,1833,1207,1926 size=700x234
2026-12-02 09:38:49 UTC  CROP  P31 P31_c01.jpg scan_box=1515,1828,1620,1896 size=700x453
2026-12-02 09:38:50 UTC  CROP  P32 P32_c01.jpg scan_box=419,1956,790,2050 size=700x177
2026-12-02 09:38:50 UTC  CROP  P33 P33_c01.jpg scan_box=989,1943,1418,2039 size=700x157
2026-12-02 09:38:50 UTC  CROP  P34 P34_c01.jpg scan_box=425,2034,1062,2109 size=700x82
2026-12-02 09:38:50 UTC  CROP  P36 P36_c01.jpg scan_box=18,865,307,1116 size=700x608
2026-12-02 09:38:50 UTC  CROP  P36 P36_c02.jpg scan_box=194,907,310,1006 size=700x597
2026-12-02 09:41:15 UTC  CROP  P02 P02_c02.jpg scan_box=760,13,844,79 size=700x550 on=G01
2026-12-02 09:41:51 UTC  READINGS  places=24 letters=47 seen_sha256=d36bcccba20f9b22588e814d15420e9a0f0bd9983dce712ecf7196f8aa198b57
2026-12-02 09:46:46 UTC  APPLY  places=24 changed=10 page_sha256=e483d51d908562bc001a46fae2724e22e4b7b562c98718a7333112f35d378fde answers_sha256=28df47686737a890d4b5e7e3c2e1467d197186aa226decaba1c80f7dd9dbde82 unknown_commands=0
2026-12-02 09:46:46 UTC  DONE  all conditions hold
2026-12-02 09:48:14 UTC  APPLY  places=24 changed=10 page_sha256=e483d51d908562bc001a46fae2724e22e4b7b562c98718a7333112f35d378fde answers_sha256=3cb01875d8847ff7f555293ab8cb0f9b7ecd0d6160352b72fb7cd54646e0e746 unknown_commands=0
2026-12-02 09:48:14 UTC  DONE  all conditions hold
2026-12-02 09:49:58 UTC  DONE  all conditions hold
```
