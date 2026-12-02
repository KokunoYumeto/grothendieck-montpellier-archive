# How the run worked: Q40_02_40_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_02_40_007

Page: cote 40, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 12:22:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:37:24 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=24
2026-12-02 11:38:46 UTC  CROP  P01 P01_c01.jpg scan_box=810,107,899,159 size=700x409
2026-12-02 11:38:46 UTC  CROP  P01 P01_c02.jpg scan_box=654,242,744,303 size=700x474
2026-12-02 11:38:46 UTC  CROP  P02 P02_c01.jpg scan_box=1137,229,1354,304 size=700x242
2026-12-02 11:38:46 UTC  CROP  P03 P03_c01.jpg scan_box=1437,436,1505,496 size=700x618
2026-12-02 11:38:47 UTC  CROP  P05 P05_c01.jpg scan_box=324,633,437,702 size=700x427
2026-12-02 11:38:47 UTC  CROP  P08 P08_c01.jpg scan_box=1060,1063,1353,1114 size=700x122
2026-12-02 11:38:47 UTC  CROP  P10 P10_c01.jpg scan_box=358,1154,933,1214 size=700x73
2026-12-02 11:38:47 UTC  CROP  P11 P11_c01.jpg scan_box=915,1239,1238,1321 size=700x178
2026-12-02 11:38:47 UTC  CROP  P11 P11_c02.jpg scan_box=1253,1245,1507,1330 size=700x234
2026-12-02 11:38:48 UTC  CROP  P12 P12_c01.jpg scan_box=912,1319,1232,1407 size=700x192
2026-12-02 11:38:48 UTC  CROP  P13 P13_c01.jpg scan_box=1461,1363,1685,1442 size=700x247
2026-12-02 11:38:48 UTC  CROP  P16 P16_c01.jpg scan_box=724,1592,822,1645 size=700x379
2026-12-02 11:38:48 UTC  CROP  P17 P17_c01.jpg scan_box=433,1704,532,1767 size=700x445
2026-12-02 11:38:48 UTC  CROP  P18 P18_c01.jpg scan_box=848,1776,1172,1920 size=700x311
2026-12-02 11:38:49 UTC  CROP  P19 P19_c01.jpg scan_box=416,1925,652,2054 size=700x383
2026-12-02 11:38:49 UTC  CROP  P20 P20_c01.jpg scan_box=1101,1897,1227,1993 size=700x533
2026-12-02 11:38:49 UTC  CROP  P21 P21_c01.jpg scan_box=1271,2024,1362,2088 size=700x492
2026-12-02 11:38:49 UTC  CROP  P22 P22_c01.jpg scan_box=1352,2031,1535,2117 size=700x329
2026-12-02 11:38:49 UTC  CROP  P23 P23_c01.jpg scan_box=904,2112,1120,2203 size=700x295
2026-12-02 11:38:50 UTC  CROP  P24 P24_c01.jpg scan_box=1505,2119,1727,2196 size=700x243
2026-12-02 11:39:51 UTC  READINGS  places=21 letters=41 seen_sha256=904e3ca266b79cc7792fd55b3f5cd28cef55e6653ae8ba6f0fb4bbbf35ddd869
2026-12-02 11:43:59 UTC  APPLY  places=21 changed=9 page_sha256=f829bfb17d6b2ffc2500af4a6af35ff7f8a8f4c94e8968e2d2e9542e7e8a3a4e answers_sha256=9e94320fc6c51d9e898e17e40b3f8254ec50ea19ce664db975a2cd0b99f13a1a unknown_commands=0
2026-12-02 11:43:59 UTC  DONE  all conditions hold
2026-12-02 12:22:27 UTC  DONE  all conditions hold
```
