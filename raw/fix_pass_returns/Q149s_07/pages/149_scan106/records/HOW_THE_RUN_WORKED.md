# How the run worked: Q149s_07_149_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_07_149_106

Page: cote 149, scan 106. Written by tools/done.py from out/progress.log, 2026-12-02 15:48:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| PLAIN | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:43:11 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=16
2026-12-02 15:44:36 UTC  CROP  P01 P01_c01.jpg scan_box=442,61,507,188 size=358x700
2026-12-02 15:44:36 UTC  CROP  P03 P03_c01.jpg scan_box=621,328,732,394 size=700x416
2026-12-02 15:44:36 UTC  CROP  P05 P05_c01.jpg scan_box=282,583,410,730 size=610x700 on=G02
2026-12-02 15:44:37 UTC  CROP  P09 P09_c01.jpg scan_box=981,1133,1157,1230 size=700x386
2026-12-02 15:44:37 UTC  CROP  P14 P14_c01.jpg scan_box=1359,1866,1651,1990 size=700x297 on=page.jpg
2026-12-02 15:44:37 UTC  CROP  P18 P18_c01.jpg scan_box=11,2285,116,2349 size=700x427
2026-12-02 15:44:37 UTC  CROP  X01 X01_c01.jpg scan_box=612,947,1006,1100 size=700x272 on=G02
2026-12-02 15:45:27 UTC  READINGS  places=6 letters=7 seen_sha256=74197592c3593472c0fe46d64f71d4caffab8055788002dd306182a9dcaa1445
2026-12-02 15:46:33 UTC  CROP  X01 X01_c02.jpg scan_box=662,1041,714,1091 size=700x673 on=G02
2026-12-02 15:47:59 UTC  APPLY  places=6 changed=2 page_sha256=b097f8be96ed28c648a7e176385f8113b006c9f72e9f0f0f2ab8bc82983464c1 answers_sha256=30d10d118d0a2b10e11e8ddcaeabb9bc6f1f9c23e1641a4a12cfdaf48262f7d3 unknown_commands=0
2026-12-02 15:48:00 UTC  DONE  all conditions hold
```
