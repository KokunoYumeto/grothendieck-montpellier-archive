# How the run worked: Q121_04_121_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_04_121_039

Page: cote 121, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:39:54 UTC  PLACES  places=13 pictures=2 his=0 placed_by_map=15
2026-12-02 11:41:22 UTC  CROP  P01 P01_c01.jpg scan_box=124,14,322,160 size=700x516
2026-12-02 11:41:22 UTC  CROP  P01 P01_c02.jpg scan_box=292,17,551,160 size=700x386
2026-12-02 11:41:22 UTC  CROP  P02 P02_c01.jpg scan_box=146,159,504,254 size=700x186
2026-12-02 11:41:22 UTC  CROP  P03 P03_c01.jpg scan_box=837,22,1210,284 size=700x492
2026-12-02 11:41:22 UTC  CROP  P03 P03_c02.jpg scan_box=993,156,1087,241 size=700x633
2026-12-02 11:41:22 UTC  CROP  P04 P04_c01.jpg scan_box=151,295,366,367 size=700x234
2026-12-02 11:41:23 UTC  CROP  P06 P06_c01.jpg scan_box=150,441,542,533 size=700x164
2026-12-02 11:41:23 UTC  CROP  P07 P07_c01.jpg scan_box=147,569,566,683 size=700x190
2026-12-02 11:41:23 UTC  CROP  P07 P07_c02.jpg scan_box=566,571,1082,683 size=700x152
2026-12-02 11:41:23 UTC  CROP  P09 P09_c01.jpg scan_box=126,378,629,501 size=700x171
2026-12-02 11:41:23 UTC  CROP  P10 P10_c01.jpg scan_box=153,901,386,1009 size=700x324 on=G02
2026-12-02 11:41:23 UTC  CROP  P11 P11_c01.jpg scan_box=1139,370,1501,470 size=700x193
2026-12-02 11:41:24 UTC  CROP  P12 P12_c01.jpg scan_box=1142,484,1386,589 size=700x301
2026-12-02 11:41:24 UTC  CROP  P12 P12_c02.jpg scan_box=1218,565,1648,676 size=700x181
2026-12-02 11:41:24 UTC  CROP  P13 P13_c01.jpg scan_box=806,708,1135,833 size=700x266
2026-12-02 11:41:24 UTC  CROP  P13 P13_c02.jpg scan_box=813,809,934,938 size=657x700
2026-12-02 11:41:24 UTC  CROP  P14 P14_c01.jpg scan_box=1172,699,1521,833 size=700x269
2026-12-02 11:41:24 UTC  CROP  P15 P15_c01.jpg scan_box=1179,835,1653,1013 size=700x263
2026-12-02 11:42:25 UTC  CROP  P09 P09_c02.jpg scan_box=155,800,621,912 size=700x168 on=G02
2026-12-02 11:44:38 UTC  READINGS  places=13 letters=26 seen_sha256=b301d1b62e78297c2eca1a3d8745591baee5bbe23459a15d2e967186bcda7ba9
2026-12-02 11:49:24 UTC  APPLY  places=13 changed=4 page_sha256=390c95526c642d6e9ed6d0b246d6bf9c6b6e3a1a1635989594967946c39988b4 answers_sha256=0c8be63e9864f075dc2e1df0359be940d8ec71695bf23857d9e36c4f6bb7bb84 unknown_commands=0
2026-12-02 11:49:24 UTC  DONE  all conditions hold
2026-12-02 12:05:29 UTC  DONE  all conditions hold
```
