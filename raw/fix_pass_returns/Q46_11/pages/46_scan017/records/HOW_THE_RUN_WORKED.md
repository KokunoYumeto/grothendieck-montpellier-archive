# How the run worked: Q46_11_46_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_11_46_017

Page: cote 46, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 15:29:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 6 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:38 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=19
2026-12-03 15:25:38 UTC  CROP  P01 P01_c01.jpg scan_box=255,113,694,183 size=700x112
2026-12-03 15:25:38 UTC  CROP  P03 P03_c01.jpg scan_box=300,323,497,393 size=700x249
2026-12-03 15:25:39 UTC  CROP  P04 P04_c01.jpg scan_box=1168,387,1246,482 size=575x700
2026-12-03 15:25:39 UTC  CROP  P05 P05_c01.jpg scan_box=323,601,440,683 size=700x491
2026-12-03 15:25:39 UTC  CROP  P07 P07_c01.jpg scan_box=856,597,952,654 size=700x416
2026-12-03 15:25:40 UTC  CROP  P09 P09_c01.jpg scan_box=318,800,776,866 size=700x101
2026-12-03 15:25:40 UTC  CROP  P12 P12_c01.jpg scan_box=879,1037,1049,1132 size=700x391
2026-12-03 15:25:40 UTC  CROP  P13 P13_c01.jpg scan_box=738,1139,884,1227 size=700x422
2026-12-03 15:25:40 UTC  CROP  P15 P15_c01.jpg scan_box=604,1251,797,1366 size=700x417
2026-12-03 15:25:41 UTC  CROP  P15 P15_c02.jpg scan_box=1116,1245,1272,1347 size=700x458
2026-12-03 15:25:41 UTC  CROP  P16 P16_c01.jpg scan_box=1171,1477,1538,1562 size=700x162
2026-12-03 15:25:41 UTC  CROP  P17 P17_c01.jpg scan_box=288,1584,482,1654 size=700x253
2026-12-03 15:25:41 UTC  CROP  P19 P19_c01.jpg scan_box=638,1835,1416,2002 size=700x150
2026-12-03 15:25:42 UTC  CROP  P20 P20_c01.jpg scan_box=49,1455,430,1987 size=501x700
2026-12-03 15:27:09 UTC  READINGS  places=13 letters=25 seen_sha256=caaed6197a40602a641123e48ad081d9b7949dac91cceeb65b0821571074a7aa
2026-12-03 15:28:19 UTC  CROP  P20 P20_c02.jpg scan_box=216,1603,338,1687 size=700x482
2026-12-03 15:29:17 UTC  APPLY  places=13 changed=5 page_sha256=da9deb8b746680aa88a986e1c6c4a2c354e3abc3a66b6d29dcf68d9513c75383 answers_sha256=84ac8b4a4b6424ecfe8c9d57cc11eaa68d012504f66d1b11c409390102f06767 unknown_commands=0
2026-12-03 15:29:17 UTC  DONE  all conditions hold
```
