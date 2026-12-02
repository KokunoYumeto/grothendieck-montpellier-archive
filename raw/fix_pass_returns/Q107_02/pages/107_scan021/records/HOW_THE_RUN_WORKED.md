# How the run worked: Q107_02_107_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q107_02_107_021

Page: cote 107, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 10 |
| kept, without a close-up | 3 |

Changed without a close-up: X02 (none (G06 x0.70)).

## The log

```
2026-12-02 12:26:13 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=37
2026-12-02 12:27:45 UTC  CROP  P05 P05_c01.jpg scan_box=1880,303,2019,423 size=700x604
2026-12-02 12:27:45 UTC  CROP  P06 P06_c01.jpg scan_box=458,468,608,598 size=700x607
2026-12-02 12:27:45 UTC  CROP  P07 P07_c01.jpg scan_box=1210,431,1631,593 size=700x269
2026-12-02 12:27:46 UTC  CROP  P08 P08_c01.jpg scan_box=341,668,695,799 size=700x259
2026-12-02 12:27:46 UTC  CROP  P10 P10_c01.jpg scan_box=767,801,1377,1036 size=700x270
2026-12-02 12:27:46 UTC  CROP  P11 P11_c01.jpg scan_box=1454,769,1890,972 size=700x326
2026-12-02 12:27:46 UTC  CROP  P15 P15_c01.jpg scan_box=235,1269,486,1369 size=700x279
2026-12-02 12:27:47 UTC  CROP  P19 P19_c01.jpg scan_box=2001,1383,2122,1450 size=700x388
2026-12-02 12:27:47 UTC  CROP  P21 P21_c01.jpg scan_box=775,1430,910,1515 size=700x441
2026-12-02 12:27:47 UTC  CROP  P24 P24_c01.jpg scan_box=744,1503,1077,1745 size=700x509
2026-12-02 12:27:47 UTC  CROP  P26 P26_c01.jpg scan_box=1014,1752,1089,1809 size=700x532
2026-12-02 12:27:48 UTC  CROP  P30 P30_c01.jpg scan_box=738,2215,1121,2360 size=700x265
2026-12-02 12:27:48 UTC  CROP  P31 P31_c01.jpg scan_box=1098,2160,1551,2291 size=700x202
2026-12-02 12:27:48 UTC  CROP  P32 P32_c01.jpg scan_box=789,2335,998,2450 size=700x385
2026-12-02 12:27:48 UTC  CROP  P32 P32_c02.jpg scan_box=1028,2327,1235,2442 size=700x389
2026-12-02 12:27:49 UTC  CROP  P33 P33_c01.jpg scan_box=257,2445,662,2569 size=700x214 on=G06
2026-12-02 12:27:49 UTC  CROP  P35 P35_c01.jpg scan_box=772,2718,880,2808 size=700x583
2026-12-02 12:27:49 UTC  CROP  P36 P36_c01.jpg scan_box=1120,2712,1255,2797 size=700x441
2026-12-02 12:27:49 UTC  CROP  P37 P37_c01.jpg scan_box=1716,2785,1921,2862 size=700x263
2026-12-02 12:27:50 UTC  CROP  P39 P39_c01.jpg scan_box=26,1864,371,2399 size=451x700 on=G05
2026-12-02 12:27:50 UTC  CROP  P39 P39_c02.jpg scan_box=20,1478,369,1964 size=503x700 on=G05
2026-12-02 12:27:50 UTC  CROP  X01 X01_c01.jpg scan_box=591,1042,831,1141 size=700x289 on=G03
2026-12-02 12:29:12 UTC  CROP  P39 P39_c03.jpg scan_box=165,1621,288,2122 size=172x700 on=G05
2026-12-02 12:29:12 UTC  CROP  P39 P39_c04.jpg scan_box=246,1478,394,2269 size=131x700 on=G05
2026-12-02 12:30:25 UTC  READINGS  places=22 letters=42 seen_sha256=8c337eab64c1ce424e6cc46b16d6b9f520d60b233ea59f618b5308ad16da5c30
2026-12-02 12:31:59 UTC  CROP  P39 P39_c05.jpg scan_box=173,1827,234,1921 size=454x700 on=G05
2026-12-02 12:32:00 UTC  CROP  P36 P36_c02.jpg scan_box=898,2721,1121,2852 size=700x411 on=G06
2026-12-02 12:34:58 UTC  APPLY  places=22 changed=11 page_sha256=229a3aecf31ba784eab5978d39f6574ad6443136586f4900880b36bdc3c48e62 answers_sha256=25eedca9808908bda911706fb7d1ec331ebd91bcdc3c12a906400d3160986792 unknown_commands=0
2026-12-02 12:34:58 UTC  DONE  all conditions hold
2026-12-02 13:03:16 UTC  DONE  all conditions hold
```
