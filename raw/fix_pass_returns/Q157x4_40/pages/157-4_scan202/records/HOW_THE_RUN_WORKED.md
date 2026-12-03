# How the run worked: Q157x4_40_157-4_202

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_40_157-4_202

Page: cote 157-4, scan 202. Written by tools/done.py from out/progress.log, 2026-12-03 16:20:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:12 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=20
2026-12-03 15:53:59 UTC  CROP  P01 P01_c01.jpg scan_box=582,102,823,174 size=700x209
2026-12-03 15:54:00 UTC  CROP  P02 P02_c01.jpg scan_box=471,394,739,504 size=700x287
2026-12-03 15:54:00 UTC  CROP  P03 P03_c01.jpg scan_box=1373,787,1660,881 size=700x229
2026-12-03 15:54:00 UTC  CROP  P08 P08_c01.jpg scan_box=1521,1248,1634,1359 size=700x688 on=G04
2026-12-03 15:54:00 UTC  CROP  P12 P12_c01.jpg scan_box=551,1690,717,1767 size=700x325
2026-12-03 15:54:00 UTC  CROP  P13 P13_c01.jpg scan_box=933,1665,1167,1777 size=700x335
2026-12-03 15:54:00 UTC  CROP  P14 P14_c01.jpg scan_box=1375,1724,1660,1850 size=700x309
2026-12-03 15:54:01 UTC  CROP  P14 P14_c02.jpg scan_box=572,1854,1120,1969 size=700x147
2026-12-03 15:54:01 UTC  CROP  P14 P14_c03.jpg scan_box=1034,1784,1662,1930 size=700x163
2026-12-03 15:54:01 UTC  CROP  P18 P18_c01.jpg scan_box=1238,2034,1428,2121 size=700x321
2026-12-03 15:54:01 UTC  CROP  P21 P21_c01.jpg scan_box=24,580,412,1178 size=454x700 on=G03
2026-12-03 15:54:01 UTC  CROP  P23 P23_c01.jpg scan_box=34,1815,335,2180 size=577x700 on=G04
2026-12-03 15:55:58 UTC  READINGS  places=10 letters=10 seen_sha256=0b281c52fff82d028c889097cc260726040eb700548a82374d72d923786f4f7e
2026-12-03 16:02:21 UTC  CROP  X01 X01_c01.jpg scan_box=910,1497,1524,1625 size=700x146 on=G03
2026-12-03 16:04:15 UTC  APPLY  places=10 changed=9 page_sha256=88eeaabde6953a8922b8e7303d3877d84b69e49baffadbbba5e53717cf1c0c88 answers_sha256=e6ffa22c242a6b7870ae72784307ed04b30b7d62716f91ae4e310fa82d85215c unknown_commands=0
2026-12-03 16:04:15 UTC  DONE  all conditions hold
2026-12-03 16:20:49 UTC  DONE  all conditions hold
```
