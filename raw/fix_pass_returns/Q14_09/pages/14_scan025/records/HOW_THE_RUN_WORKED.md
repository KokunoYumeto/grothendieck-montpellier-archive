# How the run worked: Q14_09_14_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_09_14_025

Page: cote 14, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:46 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=28
2026-12-02 11:40:57 UTC  CROP  P04 P04_c01.jpg scan_box=968,281,1073,355 size=700x493 on=G01
2026-12-02 11:40:58 UTC  CROP  P06 P06_c01.jpg scan_box=286,452,861,579 size=700x155 on=G01
2026-12-02 11:40:58 UTC  CROP  P07 P07_c01.jpg scan_box=214,595,495,695 size=700x249 on=G01
2026-12-02 11:40:58 UTC  CROP  P07 P07_c02.jpg scan_box=485,600,757,676 size=700x196 on=G01
2026-12-02 11:40:58 UTC  CROP  P10 P10_c01.jpg scan_box=1007,825,1487,903 size=700x114 on=G02
2026-12-02 11:40:58 UTC  CROP  P11 P11_c01.jpg scan_box=1315,880,1673,1010 size=700x254 on=G02
2026-12-02 11:40:59 UTC  CROP  P12 P12_c01.jpg scan_box=370,1021,621,1113 size=700x257 on=G02
2026-12-02 11:40:59 UTC  CROP  P13 P13_c01.jpg scan_box=533,1062,1129,1161 size=700x116 on=G02
2026-12-02 11:40:59 UTC  CROP  P20 P20_c01.jpg scan_box=1086,1474,1488,1557 size=700x145 on=G04
2026-12-02 11:40:59 UTC  CROP  P21 P21_c01.jpg scan_box=542,1556,1153,1662 size=700x121 on=G04
2026-12-02 11:41:00 UTC  CROP  P23 P23_c01.jpg scan_box=1055,1855,1177,1910 size=700x316 on=G04
2026-12-02 11:41:00 UTC  CROP  P24 P24_c01.jpg scan_box=1368,1852,1524,1944 size=700x413 on=G04
2026-12-02 11:41:00 UTC  CROP  P26 P26_c01.jpg scan_box=712,1990,935,2069 size=700x248 on=G05
2026-12-02 11:41:00 UTC  CROP  P29 P29_c01.jpg scan_box=1497,2047,1668,2130 size=700x340 on=G05
2026-12-02 11:42:04 UTC  READINGS  places=13 letters=24 seen_sha256=1be3c62f8a6c0e001a3ebfbcdaee10648f8b6c8d26ff209b6fc684fc06e685ec
2026-12-02 11:45:11 UTC  APPLY  places=13 changed=10 page_sha256=b6be193e8287ef1ad6f6c603e8bde7b1a8b5140eccabe8d9df66578c4c4388a0 answers_sha256=82c8d9c6504ffc3722934ddd8d256131e567861dea8178f1c44a3fcd588815e2 unknown_commands=0
2026-12-02 11:45:11 UTC  DONE  all conditions hold
2026-12-02 12:06:00 UTC  APPLY  places=13 changed=10 page_sha256=5373dd5f388722cbf0decc102d7e7e89e23dfa356373af2abb853fded9a627c1 answers_sha256=11034b2b7b9604d86e19b381d93759ed98c5ee5dd880af5a880e9ef529fc0a41 unknown_commands=0
2026-12-02 12:06:01 UTC  DONE  all conditions hold
2026-12-02 12:10:35 UTC  DONE  all conditions hold
```
