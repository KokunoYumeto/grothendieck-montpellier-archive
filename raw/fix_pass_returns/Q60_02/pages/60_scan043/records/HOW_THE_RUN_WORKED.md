# How the run worked: Q60_02_60_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_02_60_043

Page: cote 60, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:49:27 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=15
2026-12-02 11:50:24 UTC  CROP  P01 P01_c01.jpg scan_box=715,223,886,286 size=700x258
2026-12-02 11:50:24 UTC  CROP  P03 P03_c01.jpg scan_box=1131,462,1241,525 size=700x401
2026-12-02 11:50:24 UTC  CROP  P04 P04_c01.jpg scan_box=668,557,1021,633 size=700x151
2026-12-02 11:50:24 UTC  CROP  P05 P05_c01.jpg scan_box=1177,665,1257,756 size=615x700
2026-12-02 11:50:24 UTC  CROP  P06 P06_c01.jpg scan_box=999,787,1090,861 size=700x569
2026-12-02 11:50:24 UTC  CROP  P07 P07_c01.jpg scan_box=1109,911,1410,988 size=700x179
2026-12-02 11:50:25 UTC  CROP  P09 P09_c01.jpg scan_box=1494,1158,1649,1222 size=700x289
2026-12-02 11:50:25 UTC  CROP  P10 P10_c01.jpg scan_box=1196,1272,1560,1374 size=700x196
2026-12-02 11:50:25 UTC  CROP  P11 P11_c01.jpg scan_box=785,1401,1014,1511 size=700x336
2026-12-02 11:50:25 UTC  CROP  P12 P12_c01.jpg scan_box=1128,1427,1219,1496 size=700x531
2026-12-02 11:50:25 UTC  CROP  P13 P13_c01.jpg scan_box=1372,1412,1458,1495 size=700x676
2026-12-02 11:50:25 UTC  CROP  P14 P14_c01.jpg scan_box=282,1585,419,1660 size=700x383
2026-12-02 11:50:26 UTC  CROP  P15 P15_c01.jpg scan_box=1174,1875,1409,1981 size=700x316
2026-12-02 11:51:36 UTC  CROP  P08 P08_c01.jpg scan_box=1078,1030,1225,1107 size=700x367
2026-12-02 11:52:11 UTC  READINGS  places=14 letters=25 seen_sha256=858674a7c7de65660b54fa8c5530bf5ea26c30aa64bdde1c12c167a2d1b587ff
2026-12-02 11:52:34 UTC  CROP  P01 P01_c02.jpg scan_box=531,214,721,301 size=700x321
2026-12-02 11:52:35 UTC  CROP  X01 X01_c01.jpg scan_box=1019,1430,1216,1490 size=700x213 on=G02
2026-12-02 12:01:35 UTC  APPLY  places=14 changed=9 page_sha256=3fb7b3555d5fafe3ac16769d9e1f69c88187fa3698c21ce64f64965a074e2a75 answers_sha256=4bcb6425e598409c54ebe72840ce59094cf1eb79a2ca784583f06bb9324ef67b unknown_commands=0
2026-12-02 12:01:35 UTC  DONE  all conditions hold
2026-12-02 12:17:36 UTC  DONE  all conditions hold
```
