# How the run worked: Q62_06_62_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_06_62_082

Page: cote 62, scan 82. Written by tools/done.py from out/progress.log, 2026-12-02 12:03:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| PLAIN | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:42:03 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=19
2026-12-02 11:42:53 UTC  CROP  P01 P01_c01.jpg scan_box=276,42,630,136 size=700x186
2026-12-02 11:42:53 UTC  CROP  P02 P02_c01.jpg scan_box=690,36,838,145 size=700x516
2026-12-02 11:42:53 UTC  CROP  P03 P03_c01.jpg scan_box=995,221,1218,325 size=700x326
2026-12-02 11:42:53 UTC  CROP  P04 P04_c01.jpg scan_box=372,314,667,422 size=700x256
2026-12-02 11:42:54 UTC  CROP  P05 P05_c01.jpg scan_box=496,397,793,487 size=700x212
2026-12-02 11:42:54 UTC  CROP  P07 P07_c01.jpg scan_box=1144,479,1405,625 size=700x392
2026-12-02 11:42:54 UTC  CROP  P07 P07_c02.jpg scan_box=1381,512,1656,652 size=700x356
2026-12-02 11:42:54 UTC  CROP  P08 P08_c01.jpg scan_box=406,605,536,655 size=700x269
2026-12-02 11:42:54 UTC  CROP  P09 P09_c01.jpg scan_box=588,631,1615,760 size=700x88
2026-12-02 11:42:55 UTC  CROP  P10 P10_c01.jpg scan_box=421,759,810,875 size=700x209
2026-12-02 11:42:55 UTC  CROP  P10 P10_c02.jpg scan_box=807,780,1415,871 size=700x105
2026-12-02 11:42:55 UTC  CROP  P10 P10_c03.jpg scan_box=992,857,1468,1029 size=700x253
2026-12-02 11:42:55 UTC  CROP  P12 P12_c01.jpg scan_box=246,1241,379,1340 size=700x521 on=page.jpg
2026-12-02 11:42:55 UTC  CROP  P13 P13_c01.jpg scan_box=371,1252,797,1390 size=700x227 on=page.jpg
2026-12-02 11:42:55 UTC  CROP  P14 P14_c01.jpg scan_box=673,1365,863,1551 size=700x685
2026-12-02 11:42:56 UTC  CROP  P14 P14_c02.jpg scan_box=977,1359,1244,1471 size=700x294
2026-12-02 11:42:56 UTC  CROP  P15 P15_c01.jpg scan_box=482,1567,1032,1689 size=700x155
2026-12-02 11:42:56 UTC  CROP  P15 P15_c02.jpg scan_box=1116,1486,1656,1684 size=700x257
2026-12-02 11:42:56 UTC  CROP  P16 P16_c01.jpg scan_box=522,1717,1131,1820 size=700x118
2026-12-02 11:42:56 UTC  CROP  P17 P17_c01.jpg scan_box=1010,1801,1153,1877 size=700x372
2026-12-02 11:42:56 UTC  CROP  P18 P18_c01.jpg scan_box=296,1983,402,2091 size=687x700 on=G04
2026-12-02 11:42:57 UTC  CROP  P19 P19_c01.jpg scan_box=583,1970,1164,2104 size=700x161
2026-12-02 11:43:22 UTC  CROP  P10 P10_c04.jpg scan_box=1235,886,1348,990 size=700x644
2026-12-02 11:43:22 UTC  CROP  P10 P10_c05.jpg scan_box=997,865,1163,1023 size=700x666
2026-12-02 11:44:01 UTC  READINGS  places=17 letters=33 seen_sha256=4920616d69dfbb7963784d47e5436a120fd9c590b67a28cb2b74edefa181a529
2026-12-02 11:45:06 UTC  CROP  P15 P15_c03.jpg scan_box=634,1576,758,1693 size=700x660
2026-12-02 11:47:08 UTC  APPLY  places=17 changed=6 page_sha256=e54d9128e55c8154efbe339082fc566f67c514f48332d4611746748fe51fc470 answers_sha256=ecad0b662f2ea1583b84c3fc5ffd30adc11c6cdf8280d31729d4680d2bf4a8d8 unknown_commands=0
2026-12-02 11:47:08 UTC  DONE  all conditions hold
2026-12-02 12:03:51 UTC  DONE  all conditions hold
```
