# How the run worked: Q128_06_128_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_06_128_030

Page: cote 128, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 11:57:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:47:15 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=15
2026-12-02 11:48:11 UTC  CROP  P01 P01_c01.jpg scan_box=930,140,1240,235 size=700x215
2026-12-02 11:48:11 UTC  CROP  P03 P03_c01.jpg scan_box=830,238,1163,315 size=700x162
2026-12-02 11:48:11 UTC  CROP  P04 P04_c01.jpg scan_box=1341,237,1578,323 size=700x254
2026-12-02 11:48:11 UTC  CROP  P05 P05_c01.jpg scan_box=933,399,1199,518 size=700x313
2026-12-02 11:48:12 UTC  CROP  P06 P06_c01.jpg scan_box=1424,382,1666,470 size=700x255
2026-12-02 11:48:12 UTC  CROP  P07 P07_c01.jpg scan_box=444,523,902,599 size=700x116
2026-12-02 11:48:12 UTC  CROP  P08 P08_c01.jpg scan_box=314,612,782,740 size=700x191
2026-12-02 11:48:12 UTC  CROP  P09 P09_c01.jpg scan_box=369,743,679,837 size=700x212
2026-12-02 11:48:13 UTC  CROP  P11 P11_c01.jpg scan_box=1282,824,1550,892 size=700x178
2026-12-02 11:48:13 UTC  CROP  P12 P12_c01.jpg scan_box=1334,1067,1468,1140 size=700x381
2026-12-02 11:48:13 UTC  CROP  P14 P14_c01.jpg scan_box=1471,1143,1642,1215 size=700x295
2026-12-02 11:48:13 UTC  CROP  P15 P15_c01.jpg scan_box=159,1368,523,1460 size=700x177
2026-12-02 11:49:21 UTC  READINGS  places=12 letters=23 seen_sha256=21a55d3fa753c3031ac4e8b40d659bd1fcdfcb57c7d2c1a396d84110972a9050
2026-12-02 11:50:43 UTC  CROP  P15 P15_c02.jpg scan_box=924,1300,1270,1381 size=700x164
2026-12-02 11:50:43 UTC  CROP  P15 P15_c03.jpg scan_box=211,1385,514,1442 size=700x132
2026-12-02 11:51:39 UTC  APPLY  places=12 changed=6 page_sha256=859711e5a0abd4f32a047699d51d53b9c57b2c38635e76d6697061a5e08c8a7e answers_sha256=ba17e72c1a848db780ae361b71c55b9f1beff1028216ba49a23b5488b00a0318 unknown_commands=0
2026-12-02 11:51:39 UTC  DONE  all conditions hold
2026-12-02 11:57:54 UTC  DONE  all conditions hold
```
