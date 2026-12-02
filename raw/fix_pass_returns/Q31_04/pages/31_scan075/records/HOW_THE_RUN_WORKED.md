# How the run worked: Q31_04_31_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_04_31_075

Page: cote 31, scan 75. Written by tools/done.py from out/progress.log, 2026-12-02 09:18:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 13 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:56:39 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=32
2026-12-02 08:57:37 UTC  CROP  P01 P01_c01.jpg scan_box=581,109,1129,189 size=700x102
2026-12-02 08:57:37 UTC  CROP  P02 P02_c01.jpg scan_box=770,188,1133,355 size=700x322
2026-12-02 08:57:37 UTC  CROP  P03 P03_c01.jpg scan_box=282,349,539,424 size=700x204
2026-12-02 08:57:37 UTC  CROP  P04 P04_c01.jpg scan_box=788,356,1210,425 size=700x114
2026-12-02 08:57:37 UTC  CROP  P08 P08_c01.jpg scan_box=1042,482,1366,555 size=700x158
2026-12-02 08:57:37 UTC  CROP  P11 P11_c01.jpg scan_box=702,664,1039,747 size=700x172
2026-12-02 08:57:38 UTC  CROP  P12 P12_c01.jpg scan_box=941,701,1117,749 size=700x191
2026-12-02 08:57:38 UTC  CROP  P15 P15_c01.jpg scan_box=602,998,920,1054 size=700x123
2026-12-02 08:57:38 UTC  CROP  P16 P16_c01.jpg scan_box=1337,999,1578,1057 size=700x168
2026-12-02 08:57:38 UTC  CROP  P17 P17_c01.jpg scan_box=697,1063,1052,1148 size=700x168
2026-12-02 08:57:38 UTC  CROP  P19 P19_c01.jpg scan_box=529,1192,825,1268 size=700x180
2026-12-02 08:57:38 UTC  CROP  P20 P20_c01.jpg scan_box=875,1206,962,1268 size=700x499
2026-12-02 08:57:39 UTC  CROP  P21 P21_c01.jpg scan_box=875,1286,1438,1362 size=700x94
2026-12-02 08:57:39 UTC  CROP  P22 P22_c01.jpg scan_box=351,1409,725,1475 size=700x124
2026-12-02 08:57:39 UTC  CROP  P23 P23_c01.jpg scan_box=1380,1356,1620,1465 size=700x318
2026-12-02 08:57:39 UTC  CROP  P24 P24_c01.jpg scan_box=851,1600,944,1675 size=700x565
2026-12-02 08:57:39 UTC  CROP  P27 P27_c01.jpg scan_box=1140,1867,1380,1957 size=700x262
2026-12-02 08:57:39 UTC  CROP  P28 P28_c01.jpg scan_box=524,1984,634,2061 size=700x490
2026-12-02 08:57:39 UTC  CROP  P29 P29_c01.jpg scan_box=916,1970,1216,2036 size=700x154
2026-12-02 08:57:40 UTC  CROP  P30 P30_c01.jpg scan_box=1225,1974,1505,2050 size=700x190
2026-12-02 08:58:51 UTC  READINGS  places=22 letters=44 seen_sha256=0d7cff467a24486bd89e77a2ad648a18076e5c753865739113ab436d59ff5b37
2026-12-02 09:00:16 UTC  CROP  P01 P01_c02.jpg scan_box=293,106,497,177 size=700x244
2026-12-02 09:00:16 UTC  CROP  P15 P15_c02.jpg scan_box=934,937,1489,1008 size=700x90
2026-12-02 09:00:16 UTC  CROP  P27 P27_c02.jpg scan_box=1201,1865,1358,1940 size=700x334
2026-12-02 09:07:21 UTC  APPLY  places=22 changed=7 page_sha256=05b0c2905396074a3711a6e05d30a00072f172b050f2fc0e8a4bed1067732e38 answers_sha256=7229c79ba5a2097fecb49c1d5741d3a23fdae42f43c8d1f1437a6c57438c3515 unknown_commands=0
2026-12-02 09:07:21 UTC  DONE  all conditions hold
2026-12-02 09:18:19 UTC  DONE  all conditions hold
```
