# How the run worked: Q91_04_91_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_04_91_032

Page: cote 91, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 13:30:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:07:55 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=23
2026-12-02 13:09:00 UTC  CROP  P02 P02_c01.jpg scan_box=864,171,992,245 size=700x405
2026-12-02 13:09:00 UTC  CROP  P06 P06_c01.jpg scan_box=717,460,943,524 size=700x198
2026-12-02 13:09:00 UTC  CROP  P07 P07_c01.jpg scan_box=798,533,962,599 size=700x282
2026-12-02 13:09:00 UTC  CROP  P12 P12_c01.jpg scan_box=1007,1033,1189,1095 size=700x238
2026-12-02 13:09:01 UTC  CROP  P13 P13_c01.jpg scan_box=1444,1030,1637,1107 size=700x279
2026-12-02 13:09:01 UTC  CROP  P13 P13_c02.jpg scan_box=216,1073,742,1142 size=700x92
2026-12-02 13:09:01 UTC  CROP  P17 P17_c01.jpg scan_box=328,1373,480,1444 size=700x327
2026-12-02 13:09:01 UTC  CROP  P19 P19_c01.jpg scan_box=327,1450,731,1514 size=700x111
2026-12-02 13:09:02 UTC  CROP  P22 P22_c01.jpg scan_box=1063,1529,1212,1595 size=700x310
2026-12-02 13:09:02 UTC  CROP  P23 P23_c01.jpg scan_box=1243,1678,1356,1759 size=700x502
2026-12-02 13:10:20 UTC  READINGS  places=9 letters=17 seen_sha256=05f5386055265cc93db75bd4cfe813132913c53b35f2a190215473f57feb8c7c
2026-12-02 13:12:32 UTC  CROP  X01 X01_c01.jpg scan_box=558,1520,702,1583 size=700x306 on=G04
2026-12-02 13:12:32 UTC  CROP  X02 X02_c01.jpg scan_box=1177,397,1278,469 size=700x499 on=G02
2026-12-02 13:12:32 UTC  CROP  X03 X03_c01.jpg scan_box=1044,886,1226,950 size=700x246 on=G03
2026-12-02 13:12:32 UTC  CROP  X04 X04_c01.jpg scan_box=1267,1102,1483,1171 size=700x224 on=G03
2026-12-02 13:12:32 UTC  CROP  X05 X05_c01.jpg scan_box=325,1166,424,1239 size=700x516 on=G03
2026-12-02 13:12:32 UTC  CROP  X06 X06_c01.jpg scan_box=1220,1241,1327,1307 size=700x432 on=G03
2026-12-02 13:17:28 UTC  APPLY  places=9 changed=13 page_sha256=92c538561214e812f1be8e9ae5503c2e186973da461fc5aec1fb8c0aae4357e3 answers_sha256=1998799e26752019f5cebef7e337c7ebea07d990ae582b4849962157c18d6cac unknown_commands=0
2026-12-02 13:17:29 UTC  DONE  all conditions hold
2026-12-02 13:20:36 UTC  APPLY  places=9 changed=13 page_sha256=92c538561214e812f1be8e9ae5503c2e186973da461fc5aec1fb8c0aae4357e3 answers_sha256=1fe1d3d3bf10d1b14a3ac75cb4ca405a26ddb97683a91b7b0501de2d4a27cd2e unknown_commands=0
2026-12-02 13:20:37 UTC  DONE  all conditions hold
2026-12-02 13:23:54 UTC  DONE  all conditions hold
2026-12-02 13:30:36 UTC  DONE  all conditions hold
```
