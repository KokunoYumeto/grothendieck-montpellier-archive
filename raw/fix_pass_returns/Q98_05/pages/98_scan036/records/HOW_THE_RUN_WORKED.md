# How the run worked: Q98_05_98_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_05_98_036

Page: cote 98, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:49:07 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=22
2026-12-02 11:50:28 UTC  CROP  P02 P02_c01.jpg scan_box=297,173,675,238 size=700x120
2026-12-02 11:50:28 UTC  CROP  P03 P03_c01.jpg scan_box=1046,174,1260,258 size=700x275
2026-12-02 11:50:28 UTC  CROP  P04 P04_c01.jpg scan_box=1001,295,1238,368 size=700x216
2026-12-02 11:50:28 UTC  CROP  P05 P05_c01.jpg scan_box=1054,376,1446,484 size=700x193 on=G01
2026-12-02 11:50:28 UTC  CROP  P06 P06_c01.jpg scan_box=1062,498,1591,572 size=700x98
2026-12-02 11:50:28 UTC  CROP  P07 P07_c01.jpg scan_box=830,730,1275,837 size=700x168
2026-12-02 11:50:28 UTC  CROP  P07 P07_c02.jpg scan_box=1258,729,1656,841 size=700x197
2026-12-02 11:50:29 UTC  CROP  P08 P08_c01.jpg scan_box=964,940,1093,1047 size=700x581
2026-12-02 11:50:29 UTC  CROP  P11 P11_c01.jpg scan_box=953,1185,1059,1248 size=700x416
2026-12-02 11:50:29 UTC  CROP  P12 P12_c01.jpg scan_box=330,1278,671,1360 size=700x168
2026-12-02 11:50:29 UTC  CROP  P15 P15_c01.jpg scan_box=331,1500,1467,1573 size=700x45
2026-12-02 11:50:29 UTC  CROP  P16 P16_c01.jpg scan_box=374,1711,561,1797 size=700x322
2026-12-02 11:50:29 UTC  CROP  P17 P17_c01.jpg scan_box=462,1826,604,1915 size=700x439
2026-12-02 11:50:30 UTC  CROP  P19 P19_c01.jpg scan_box=318,1958,554,2060 size=700x303
2026-12-02 11:50:30 UTC  CROP  P22 P22_c01.jpg scan_box=1322,1991,1470,2076 size=700x402
2026-12-02 11:50:30 UTC  CROP  P23 P23_c01.jpg scan_box=19,503,317,1004 size=416x700
2026-12-02 11:50:30 UTC  CROP  P23 P23_c02.jpg scan_box=15,942,351,1588 size=364x700
2026-12-02 11:52:29 UTC  CROP  P15 P15_c02.jpg scan_box=839,1495,1415,1576 size=700x98
2026-12-02 11:53:12 UTC  READINGS  places=17 letters=34 seen_sha256=778569edd53e7a0d6ab6be91fb291f20c0521d7bd9d4443f3cb3314db15ddeeb
2026-12-02 11:55:17 UTC  CROP  X03 X03_c01.jpg scan_box=1129,1584,1598,1687 size=700x154 on=page.jpg
2026-12-02 11:56:45 UTC  APPLY  places=17 changed=11 page_sha256=daff783834f5169df0db4c054ae2834aab5e3b42de335d1cab1f150dd54256fa answers_sha256=d91f4fbf949f7a09f48e21ac036f244125923653ef9a3d7fc960a424a0be3e0b unknown_commands=0
2026-12-02 11:56:45 UTC  DONE  all conditions hold
2026-12-02 12:09:11 UTC  DONE  all conditions hold
```
