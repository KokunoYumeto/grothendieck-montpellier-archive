# How the run worked: Q157x5_33_157-5_169

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_33_157-5_169

Page: cote 157-5, scan 169. Written by tools/done.py from out/progress.log, 2026-12-03 16:25:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:06:57 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=17
2026-12-03 16:08:36 UTC  CROP  P03 P03_c01.jpg scan_box=813,319,1315,485 size=700x231
2026-12-03 16:08:37 UTC  CROP  P04 P04_c01.jpg scan_box=683,599,821,721 size=700x619
2026-12-03 16:08:37 UTC  CROP  P04 P04_c02.jpg scan_box=987,711,1107,848 size=613x700
2026-12-03 16:08:37 UTC  CROP  P04 P04_c03.jpg scan_box=1466,684,1599,796 size=700x589
2026-12-03 16:08:37 UTC  CROP  P05 P05_c01.jpg scan_box=274,876,728,1067 size=700x294
2026-12-03 16:08:37 UTC  CROP  P06 P06_c01.jpg scan_box=704,1037,1454,1320 size=700x264
2026-12-03 16:08:38 UTC  CROP  P07 P07_c01.jpg scan_box=322,1429,1003,1608 size=700x184
2026-12-03 16:08:38 UTC  CROP  P08 P08_c01.jpg scan_box=1290,1612,1480,1736 size=700x457 on=G04
2026-12-03 16:08:38 UTC  CROP  P09 P09_c01.jpg scan_box=1418,1701,1636,1857 size=700x501 on=G04
2026-12-03 16:08:38 UTC  CROP  P09 P09_c02.jpg scan_box=1142,1721,1411,1850 size=700x336 on=G04
2026-12-03 16:08:39 UTC  CROP  P10 P10_c01.jpg scan_box=361,1892,553,2029 size=700x499 on=G04
2026-12-03 16:08:39 UTC  CROP  P16 P16_c01.jpg scan_box=1421,2133,1636,2229 size=700x313
2026-12-03 16:10:33 UTC  CROP  P04 P04_c04.jpg scan_box=734,832,846,934 size=700x638
2026-12-03 16:11:30 UTC  READINGS  places=9 letters=9 seen_sha256=0255c76139a76c894c74eae5bef8a6eafd2619229a43ce734a2ca825197a60ce
2026-12-03 16:16:10 UTC  CROP  X01 X01_c01.jpg scan_box=1258,2207,1453,2298 size=700x327 on=G04
2026-12-03 16:16:11 UTC  CROP  X02 X02_c01.jpg scan_box=479,1572,1015,1716 size=700x188 on=G04
2026-12-03 16:20:21 UTC  APPLY  places=9 changed=10 page_sha256=9e2b143685df8e695160ab490d13cd5e778541121d4573882ee917b737697785 answers_sha256=a1877212838f73cb010136083561021eb2e21078df7c50779bf9a3ec38422b2b unknown_commands=0
2026-12-03 16:20:21 UTC  DONE  all conditions hold
2026-12-03 16:25:57 UTC  DONE  all conditions hold
```
