# How the run worked: Q60_05_60_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_05_60_021

Page: cote 60, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:44:50 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=9
2026-12-02 12:46:22 UTC  CROP  P02 P02_c01.jpg scan_box=354,370,748,505 size=700x240
2026-12-02 12:46:22 UTC  CROP  P02 P02_c02.jpg scan_box=343,695,551,808 size=700x380 on=G02
2026-12-02 12:46:22 UTC  CROP  P03 P03_c01.jpg scan_box=785,936,1338,1066 size=700x165 on=G03
2026-12-02 12:46:23 UTC  CROP  P04 P04_c01.jpg scan_box=1117,1074,1663,1226 size=700x195 on=G03
2026-12-02 12:46:23 UTC  CROP  P05 P05_c01.jpg scan_box=185,1167,782,1234 size=700x79
2026-12-02 12:46:23 UTC  CROP  P06 P06_c01.jpg scan_box=157,1273,247,1503 size=274x700
2026-12-02 12:46:24 UTC  CROP  P07 P07_c01.jpg scan_box=1227,1369,1661,1516 size=700x237
2026-12-02 12:46:24 UTC  CROP  P08 P08_c01.jpg scan_box=1294,1570,1568,1662 size=700x235
2026-12-02 12:46:24 UTC  CROP  P10 P10_c01.jpg scan_box=1276,7,1669,240 size=700x415 on=page.jpg
2026-12-02 12:46:25 UTC  CROP  P11 P11_c01.jpg scan_box=1254,278,1629,484 size=700x385 on=G01
2026-12-02 12:47:01 UTC  READINGS  places=9 letters=17 seen_sha256=159c4b799ca56694393a8997c55e8e1301b3fb6ef6376e579072e16fca23cad7
2026-12-02 12:47:38 UTC  CROP  P06 P06_c02.jpg scan_box=414,1213,542,1271 size=700x317
2026-12-02 12:47:38 UTC  CROP  P04 P04_c02.jpg scan_box=795,1092,902,1177 size=700x556 on=G03
2026-12-02 12:47:39 UTC  CROP  P11 P11_c02.jpg scan_box=1306,468,1487,550 size=700x317 on=G02
2026-12-02 12:50:29 UTC  APPLY  places=9 changed=5 page_sha256=529e042f39373dc059f54a238c3e72fa241d855c5bb2019adcff7e4ac3eca3c7 answers_sha256=192461d0fb4a82b3292e777570b5bdab11f479691d4fac38fea08bd662368725 unknown_commands=0
2026-12-02 12:50:29 UTC  DONE  all conditions hold
2026-12-02 13:29:20 UTC  DONE  all conditions hold
```
