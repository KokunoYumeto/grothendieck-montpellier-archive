# How the run worked: Q137_07_137_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_07_137_030

Page: cote 137, scan 30. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:28 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=14
2026-12-03 15:37:15 UTC  CROP  P01 P01_c01.jpg scan_box=595,217,934,287 size=700x145
2026-12-03 15:37:15 UTC  CROP  P03 P03_c01.jpg scan_box=752,370,912,439 size=700x302
2026-12-03 15:37:16 UTC  CROP  P04 P04_c01.jpg scan_box=534,812,627,882 size=700x527 on=G03
2026-12-03 15:37:16 UTC  CROP  P07 P07_c01.jpg scan_box=1118,1041,1474,1160 size=700x234 on=page.jpg
2026-12-03 15:37:17 UTC  CROP  P07 P07_c02.jpg scan_box=327,1158,550,1238 size=700x251
2026-12-03 15:37:17 UTC  CROP  P08 P08_c01.jpg scan_box=910,1148,1485,1419 size=700x330 on=page.jpg
2026-12-03 15:37:17 UTC  CROP  P09 P09_c01.jpg scan_box=344,1474,833,1558 size=700x120
2026-12-03 15:37:18 UTC  CROP  P10 P10_c01.jpg scan_box=1317,1484,1406,1561 size=700x606
2026-12-03 15:37:18 UTC  CROP  P11 P11_c01.jpg scan_box=893,1571,992,1644 size=700x516
2026-12-03 15:37:19 UTC  CROP  P12 P12_c01.jpg scan_box=351,1691,756,1826 size=700x233
2026-12-03 15:37:19 UTC  CROP  P14 P14_c01.jpg scan_box=931,2011,1232,2092 size=700x188
2026-12-03 15:38:17 UTC  READINGS  places=10 letters=19 seen_sha256=1c495ac1d88af8a4d99271dc1f59c23855a9e4129a771126f336ba29368bd24d
2026-12-03 15:38:56 UTC  CROP  P03 P03_c02.jpg scan_box=740,367,1147,440 size=700x126
2026-12-03 15:40:22 UTC  CROP  X01 X01_c01.jpg scan_box=1293,1398,1405,1470 size=700x450 on=G05
2026-12-03 15:42:11 UTC  APPLY  places=10 changed=7 page_sha256=8cf05aba53aa1abb57aaed509f912fe78553c6f19dc27308f67ac07dceeb7c0b answers_sha256=5e8738605e2c458aba16a839ea9f67a7730b0057139f3e3fe5cd299589075937 unknown_commands=0
2026-12-03 15:42:11 UTC  DONE  all conditions hold
2026-12-03 15:57:31 UTC  DONE  all conditions hold
```
