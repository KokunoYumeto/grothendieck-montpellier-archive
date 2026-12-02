# How the run worked: Q98_03_98_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_03_98_019

Page: cote 98, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:40:19 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=18
2026-12-02 11:42:45 UTC  CROP  P06 P06_c01.jpg scan_box=1083,1442,1275,1515 size=700x266 on=page.jpg
2026-12-02 11:42:45 UTC  CROP  P18 P18_c01.jpg scan_box=937,433,1259,510 size=700x167 on=G01
2026-12-02 11:42:45 UTC  CROP  P19 P19_c01.jpg scan_box=1248,133,1492,347 size=700x614 on=page.jpg
2026-12-02 11:42:46 UTC  CROP  P20 P20_c01.jpg scan_box=1026,26,1279,126 size=700x277
2026-12-02 11:42:46 UTC  CROP  P21 P21_c01.jpg scan_box=34,2046,176,2134 size=700x434
2026-12-02 11:42:46 UTC  CROP  P22 P22_c01.jpg scan_box=122,1839,298,1913 size=700x294
2026-12-02 11:42:46 UTC  CROP  P09 P09_c01.jpg scan_box=675,1221,747,1271 size=700x486 on=G04
2026-12-02 11:42:46 UTC  CROP  P13 P13_c01.jpg scan_box=350,913,570,969 size=700x178 on=G03
2026-12-02 11:43:36 UTC  READINGS  places=6 letters=9 seen_sha256=c0b55f999e37bdd8adc5609ac297a1c824db186fe16f68c5c4a2bf92d9f8f093
2026-12-02 11:46:22 UTC  CROP  X01 X01_c01.jpg scan_box=62,296,504,365 size=700x109 on=G01
2026-12-02 11:46:23 UTC  CROP  X02 X02_c01.jpg scan_box=444,154,665,228 size=700x234 on=G01
2026-12-02 11:47:31 UTC  APPLY  places=6 changed=6 page_sha256=318a294c4f63c3f371c9dc6bf7dc6af974639b484a7f1784b5ea4c34a3fbfade answers_sha256=4c965e0c533bd9241d1af358e75a1c73b04646812a54109c861d6ef61f629001 unknown_commands=0
2026-12-02 11:47:31 UTC  DONE  all conditions hold
2026-12-02 12:44:11 UTC  DONE  all conditions hold
```
