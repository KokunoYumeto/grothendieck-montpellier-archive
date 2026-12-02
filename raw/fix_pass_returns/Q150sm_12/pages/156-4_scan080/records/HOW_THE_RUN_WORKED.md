# How the run worked: Q150sm_12_156-4_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q150sm_12_156-4_080

Page: cote 156-4, scan 80. Written by tools/done.py from out/progress.log, 2026-12-02 16:26:58 UTC.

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
| a letter | 7 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:02:47 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=25
2026-12-02 16:04:22 UTC  CROP  P02 P02_c01.jpg scan_box=793,332,878,403 size=700x585
2026-12-02 16:04:23 UTC  CROP  P03 P03_c01.jpg scan_box=1265,392,1660,486 size=700x167
2026-12-02 16:04:23 UTC  CROP  P04 P04_c01.jpg scan_box=1007,480,1406,567 size=700x153
2026-12-02 16:04:24 UTC  CROP  P05 P05_c01.jpg scan_box=563,682,654,762 size=700x615
2026-12-02 16:04:24 UTC  CROP  P06 P06_c01.jpg scan_box=662,679,874,753 size=700x244
2026-12-02 16:04:25 UTC  CROP  P07 P07_c01.jpg scan_box=325,797,530,885 size=700x300
2026-12-02 16:04:25 UTC  CROP  P08 P08_c01.jpg scan_box=786,753,1065,845 size=700x231
2026-12-02 16:04:26 UTC  CROP  P09 P09_c01.jpg scan_box=655,875,746,971 size=664x700
2026-12-02 16:04:26 UTC  CROP  P10 P10_c01.jpg scan_box=1212,1000,1441,1154 size=700x471
2026-12-02 16:04:27 UTC  CROP  P11 P11_c01.jpg scan_box=597,1115,678,1181 size=700x570
2026-12-02 16:04:27 UTC  CROP  P12 P12_c01.jpg scan_box=1090,1172,1418,1261 size=700x190
2026-12-02 16:04:28 UTC  CROP  P15 P15_c01.jpg scan_box=860,1368,1240,1467 size=700x182
2026-12-02 16:04:28 UTC  CROP  P16 P16_c01.jpg scan_box=1291,1366,1410,1450 size=700x494
2026-12-02 16:04:29 UTC  CROP  P17 P17_c01.jpg scan_box=328,1517,693,1654 size=700x263
2026-12-02 16:04:29 UTC  CROP  P19 P19_c01.jpg scan_box=320,1664,424,1731 size=700x451
2026-12-02 16:04:30 UTC  CROP  P21 P21_c01.jpg scan_box=520,1796,980,1938 size=700x216
2026-12-02 16:04:30 UTC  CROP  P22 P22_c01.jpg scan_box=530,1935,675,2022 size=700x420
2026-12-02 16:04:31 UTC  CROP  P23 P23_c01.jpg scan_box=1217,1869,1598,1953 size=700x154
2026-12-02 16:04:31 UTC  CROP  P24 P24_c01.jpg scan_box=782,1989,1068,2089 size=700x245
2026-12-02 16:04:32 UTC  CROP  P25 P25_c01.jpg scan_box=684,2109,853,2182 size=700x302
2026-12-02 16:22:30 UTC  CROP  P10 P10_c02.jpg scan_box=1259,1075,1412,1146 size=700x325
2026-12-02 16:22:30 UTC  CROP  P25 P25_c02.jpg scan_box=684,2120,843,2169 size=700x216
2026-12-02 16:23:02 UTC  READINGS  places=20 letters=33 seen_sha256=b8334670aad31c4c6f4b5ce815f1e1060278a4d88bcb3c14dd36d88ef0f2c734
2026-12-02 16:26:12 UTC  APPLY  places=20 changed=7 page_sha256=3085af58c28ab50f5f7b3cc4a1942d1dfeca8354a75cd62d5537c5597f865c5a answers_sha256=a0032f6125865dcca42112d6a7052390c45981dbfa4225a5fe7553d21b7e81cc unknown_commands=0
2026-12-02 16:26:12 UTC  DONE  all conditions hold
2026-12-02 16:26:58 UTC  DONE  all conditions hold
```
