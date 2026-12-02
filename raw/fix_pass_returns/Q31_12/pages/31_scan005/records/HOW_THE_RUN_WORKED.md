# How the run worked: Q31_12_31_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_12_31_005

Page: cote 31, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 12:54:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: P10 (none (G03 x1.00)).

## The log

```
2026-12-02 12:27:23 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=15
2026-12-02 12:28:26 UTC  CROP  P04 P04_c01.jpg scan_box=747,188,928,302 size=700x441
2026-12-02 12:28:27 UTC  CROP  P05 P05_c01.jpg scan_box=1015,480,1160,565 size=700x410
2026-12-02 12:28:27 UTC  CROP  P06 P06_c01.jpg scan_box=950,573,1250,661 size=700x205
2026-12-02 12:28:27 UTC  CROP  P07 P07_c01.jpg scan_box=1309,659,1480,736 size=700x315
2026-12-02 12:28:27 UTC  CROP  P08 P08_c01.jpg scan_box=779,1050,1129,1130 size=700x160
2026-12-02 12:28:27 UTC  CROP  P13 P13_c01.jpg scan_box=1152,1718,1654,1812 size=700x131
2026-12-02 12:28:28 UTC  CROP  P14 P14_c01.jpg scan_box=933,1791,1513,1887 size=700x116
2026-12-02 12:28:28 UTC  CROP  P15 P15_c01.jpg scan_box=595,1910,1312,2093 size=700x179
2026-12-02 12:28:28 UTC  CROP  X02 X02_c01.jpg scan_box=42,973,160,1584 size=135x700 on=page.jpg
2026-12-02 12:28:28 UTC  CROP  X02 X02_c02.jpg scan_box=42,522,172,1023 size=182x700 on=page.jpg
2026-12-02 12:29:42 UTC  CROP  P13 P13_c02.jpg scan_box=1394,1713,1530,1787 size=700x381
2026-12-02 12:29:43 UTC  CROP  X02 X02_c03.jpg scan_box=7,1511,172,1717 size=561x700 on=page.jpg
2026-12-02 12:30:27 UTC  READINGS  places=9 letters=17 seen_sha256=ec6baeaa73c389dc677614e27b6885f3850c35d390a5c51a1dcd05ebc377645c
2026-12-02 12:32:47 UTC  CROP  X01 X01_c01.jpg scan_box=272,794,376,896 size=700x687 on=G02
2026-12-02 12:34:54 UTC  APPLY  places=9 changed=8 page_sha256=67b973ea77b8dbc56366fdc697829b457539fb1894d9b859aeba46f4b8ed90ed answers_sha256=440cd816db637ead2a13e7f8d305f56b100990e6d670e38e061267ccda2ff7da unknown_commands=0
2026-12-02 12:34:55 UTC  DONE  all conditions hold
2026-12-02 12:54:00 UTC  DONE  all conditions hold
```
