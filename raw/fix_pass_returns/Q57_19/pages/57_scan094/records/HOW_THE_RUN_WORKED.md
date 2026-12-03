# How the run worked: Q57_19_57_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_19_57_094

Page: cote 57, scan 94. Written by tools/done.py from out/progress.log, 2026-12-03 11:59:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:55:27 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=11
2026-12-03 11:56:32 UTC  CROP  P01 P01_c01.jpg scan_box=206,75,452,158 size=700x236
2026-12-03 11:56:32 UTC  CROP  P01 P01_c02.jpg scan_box=476,73,886,162 size=700x152
2026-12-03 11:56:32 UTC  CROP  P01 P01_c03.jpg scan_box=542,161,987,248 size=700x137
2026-12-03 11:56:32 UTC  CROP  P01 P01_c04.jpg scan_box=1069,159,1550,250 size=700x132
2026-12-03 11:56:32 UTC  CROP  P02 P02_c01.jpg scan_box=1266,295,1379,359 size=700x396
2026-12-03 11:56:32 UTC  CROP  P03 P03_c01.jpg scan_box=1088,376,1295,440 size=700x216
2026-12-03 11:56:32 UTC  CROP  P05 P05_c01.jpg scan_box=920,464,1241,535 size=700x155
2026-12-03 11:56:33 UTC  CROP  P06 P06_c01.jpg scan_box=1163,628,1566,705 size=700x134
2026-12-03 11:56:33 UTC  CROP  P07 P07_c01.jpg scan_box=229,739,422,823 size=700x305
2026-12-03 11:56:33 UTC  CROP  P08 P08_c01.jpg scan_box=791,732,1052,823 size=700x244
2026-12-03 11:56:33 UTC  CROP  P10 P10_c01.jpg scan_box=572,1115,943,1219 size=700x196
2026-12-03 11:56:33 UTC  CROP  P11 P11_c01.jpg scan_box=632,1315,1208,1416 size=700x123
2026-12-03 11:56:33 UTC  CROP  P11 P11_c02.jpg scan_box=1174,1432,1680,1551 size=700x165
2026-12-03 11:56:33 UTC  CROP  P12 P12_c01.jpg scan_box=171,1148,567,1614 size=595x700 on=G03
2026-12-03 11:56:34 UTC  CROP  P13 P13_c01.jpg scan_box=133,1759,236,1839 size=700x544 on=G03
2026-12-03 11:57:40 UTC  READINGS  places=11 letters=20 seen_sha256=53e730134f621a8445bfd75ad32138b68e6ac1058b69306a0730ff4c4a6116ce
2026-12-03 11:59:28 UTC  APPLY  places=11 changed=7 page_sha256=fbe05cbee334a398fbfa45678751ac93e52315d9e1bc6451bfef505d3f6bf202 answers_sha256=ef86faef6349f8d6d639ae89aa6129a1583db6e4fa96c6be00d765065c4a0ab7 unknown_commands=0
2026-12-03 11:59:28 UTC  DONE  all conditions hold
```
