# How the run worked: Q62_11_62_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_11_62_014

Page: cote 62, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 12:21:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:45:26 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=25
2026-12-02 11:46:55 UTC  CROP  P02 P02_c01.jpg scan_box=1447,387,1528,465 size=700x674
2026-12-02 11:46:55 UTC  CROP  P07 P07_c01.jpg scan_box=1409,464,1518,533 size=700x443
2026-12-02 11:46:55 UTC  CROP  P08 P08_c01.jpg scan_box=279,568,350,673 size=473x700
2026-12-02 11:46:55 UTC  CROP  P09 P09_c01.jpg scan_box=543,649,832,734 size=700x206
2026-12-02 11:46:55 UTC  CROP  P10 P10_c01.jpg scan_box=765,624,929,715 size=700x388
2026-12-02 11:46:56 UTC  CROP  P11 P11_c01.jpg scan_box=891,737,1013,804 size=700x384
2026-12-02 11:46:56 UTC  CROP  P13 P13_c01.jpg scan_box=330,988,658,1070 size=700x175
2026-12-02 11:46:56 UTC  CROP  P14 P14_c01.jpg scan_box=1204,958,1533,1039 size=700x172
2026-12-02 11:46:56 UTC  CROP  P15 P15_c01.jpg scan_box=701,1024,891,1107 size=700x306
2026-12-02 11:46:56 UTC  CROP  P16 P16_c01.jpg scan_box=738,1132,877,1257 size=700x629
2026-12-02 11:46:57 UTC  CROP  P18 P18_c01.jpg scan_box=303,1363,773,1495 size=700x197
2026-12-02 11:46:57 UTC  CROP  P19 P19_c01.jpg scan_box=1208,1322,1637,1424 size=700x166
2026-12-02 11:46:57 UTC  CROP  P24 P24_c01.jpg scan_box=890,2048,1005,2100 size=700x317
2026-12-02 11:46:57 UTC  CROP  P25 P25_c01.jpg scan_box=783,2071,1197,2138 size=700x113
2026-12-02 11:48:51 UTC  READINGS  places=14 letters=28 seen_sha256=566e876040be646d29a385ef24efc6aac9eb5f84f54f939b0700efc9981ecce9
2026-12-02 11:51:36 UTC  CROP  P25 P25_c02.jpg scan_box=1169,2054,1471,2138 size=700x195
2026-12-02 11:51:36 UTC  CROP  X01 X01_c01.jpg scan_box=1519,1125,1643,1194 size=700x390 on=G02
2026-12-02 11:53:49 UTC  APPLY  places=14 changed=7 page_sha256=5e7678a689064c923e86c2b0f187a4a0978e2f53d5e6b9c36e2fca9fb8e30e9e answers_sha256=d5da49ff54f2b6a4e6a760fd00f1e4636df1c765e9d1bdd526436cb9c5297631 unknown_commands=0
2026-12-02 11:53:49 UTC  DONE  all conditions hold
2026-12-02 12:21:31 UTC  DONE  all conditions hold
```
