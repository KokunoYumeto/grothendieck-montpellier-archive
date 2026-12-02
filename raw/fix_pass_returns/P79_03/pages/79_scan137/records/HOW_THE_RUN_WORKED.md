# How the run worked: P79_03_79_137

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_03_79_137

Page: cote 79, scan 137. Written by tools/done.py from out/progress.log, 2026-12-02 08:17:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 10 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 20 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:09:18 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=26
2026-12-02 08:10:28 UTC  CROP  P01 P01_c01.jpg scan_box=1280,34,1412,120 size=700x456
2026-12-02 08:10:29 UTC  CROP  P02 P02_c01.jpg scan_box=626,341,909,425 size=700x208
2026-12-02 08:10:32 UTC  CROP  P02 P02_c02.jpg scan_box=1390,249,1586,373 size=700x443
2026-12-02 08:10:33 UTC  CROP  P02 P02_c03.jpg scan_box=904,272,1154,339 size=700x188
2026-12-02 08:10:33 UTC  CROP  P03 P03_c01.jpg scan_box=1378,590,1663,696 size=700x260
2026-12-02 08:10:34 UTC  CROP  P05 P05_c01.jpg scan_box=1326,824,1432,891 size=700x442
2026-12-02 08:10:34 UTC  CROP  P06 P06_c01.jpg scan_box=435,1054,571,1153 size=700x510
2026-12-02 08:10:35 UTC  CROP  P07 P07_c01.jpg scan_box=287,1171,418,1252 size=700x433
2026-12-02 08:10:35 UTC  CROP  P08 P08_c01.jpg scan_box=973,1129,1120,1224 size=700x452
2026-12-02 08:10:36 UTC  CROP  P09 P09_c01.jpg scan_box=603,1262,746,1369 size=700x524
2026-12-02 08:10:36 UTC  CROP  P09 P09_c02.jpg scan_box=872,1249,1042,1357 size=700x445
2026-12-02 08:10:37 UTC  CROP  P10 P10_c01.jpg scan_box=579,1351,696,1448 size=700x580
2026-12-02 08:10:37 UTC  CROP  P11 P11_c01.jpg scan_box=913,1322,1205,1443 size=700x290
2026-12-02 08:10:37 UTC  CROP  P12 P12_c01.jpg scan_box=487,1494,566,1561 size=700x594
2026-12-02 08:10:38 UTC  CROP  P13 P13_c01.jpg scan_box=903,1436,1008,1531 size=700x633
2026-12-02 08:10:38 UTC  CROP  P15 P15_c01.jpg scan_box=351,1577,601,1672 size=700x266
2026-12-02 08:10:39 UTC  CROP  P17 P17_c01.jpg scan_box=1073,1618,1186,1699 size=700x502
2026-12-02 08:10:39 UTC  CROP  P18 P18_c01.jpg scan_box=1174,1789,1505,1907 size=700x250
2026-12-02 08:10:39 UTC  CROP  P20 P20_c01.jpg scan_box=663,1935,822,2028 size=700x409
2026-12-02 08:10:40 UTC  CROP  P21 P21_c01.jpg scan_box=1034,1995,1131,2086 size=700x657
2026-12-02 08:10:40 UTC  CROP  P22 P22_c01.jpg scan_box=696,2096,983,2173 size=700x188
2026-12-02 08:10:41 UTC  CROP  P23 P23_c01.jpg scan_box=1012,2081,1126,2155 size=700x454
2026-12-02 08:10:41 UTC  CROP  P24 P24_c01.jpg scan_box=700,2151,928,2255 size=700x319
2026-12-02 08:10:41 UTC  CROP  P24 P24_c02.jpg scan_box=1165,2107,1650,2197 size=700x130
2026-12-02 08:10:42 UTC  CROP  P26 P26_c01.jpg scan_box=1027,2184,1531,2302 size=700x164
2026-12-02 08:12:16 UTC  CROP  P09 P09_c03.jpg scan_box=948,1274,1012,1357 size=540x700
2026-12-02 08:12:16 UTC  CROP  P24 P24_c03.jpg scan_box=1475,2107,1650,2177 size=700x280
2026-12-02 08:13:35 UTC  READINGS  places=23 letters=46 seen_sha256=fb31d9a9829e7fb2fd6fa4608b86de085c2c1e9f4229d51a5a0e90039b3b4be5
2026-12-02 08:16:42 UTC  APPLY  places=23 changed=11 page_sha256=6b68206248c26000e9f27ca47511ef36fa3e1980528f857adcb994841c58ec1b answers_sha256=3e1dd7937d17223d958fbe5e38940ce9e11251bc3926a6277a7fb204eeba56a9 unknown_commands=0
2026-12-02 08:16:42 UTC  DONE  all conditions hold
2026-12-02 08:17:23 UTC  DONE  all conditions hold
```
