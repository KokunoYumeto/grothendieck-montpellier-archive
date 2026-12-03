# How the run worked: Q157x5_56_157-5_283

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_56_157-5_283

Page: cote 157-5, scan 283. Written by tools/done.py from out/progress.log, 2026-12-03 15:48:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:53 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=19
2026-12-03 15:45:07 UTC  CROP  P01 P01_c01.jpg scan_box=745,101,868,199 size=700x558
2026-12-03 15:45:07 UTC  CROP  P02 P02_c01.jpg scan_box=923,192,1047,302 size=700x621
2026-12-03 15:45:07 UTC  CROP  P03 P03_c01.jpg scan_box=642,270,1109,417 size=700x220
2026-12-03 15:45:08 UTC  CROP  P05 P05_c01.jpg scan_box=601,601,693,683 size=700x624
2026-12-03 15:45:08 UTC  CROP  P08 P08_c01.jpg scan_box=1426,947,1581,1062 size=700x519
2026-12-03 15:45:08 UTC  CROP  P10 P10_c01.jpg scan_box=1098,1214,1634,1368 size=700x201
2026-12-03 15:45:08 UTC  CROP  P13 P13_c01.jpg scan_box=1419,1645,1637,1784 size=700x446
2026-12-03 15:45:09 UTC  CROP  P16 P16_c01.jpg scan_box=1396,1944,1666,2052 size=700x280
2026-12-03 15:45:09 UTC  CROP  P17 P17_c01.jpg scan_box=320,2140,428,2243 size=700x668
2026-12-03 15:45:09 UTC  CROP  P18 P18_c01.jpg scan_box=1224,2036,1591,2139 size=700x196
2026-12-03 15:45:09 UTC  CROP  P19 P19_c01.jpg scan_box=1029,2117,1382,2228 size=700x220
2026-12-03 15:46:18 UTC  READINGS  places=10 letters=10 seen_sha256=2066322784c6e3923cd3ba3ea7679297e153340ebd95af8781af8ece4a90a45c
2026-12-03 15:47:29 UTC  CROP  P10 P10_c02.jpg scan_box=299,1472,504,1592 size=700x410 on=G03
2026-12-03 15:48:58 UTC  APPLY  places=10 changed=10 page_sha256=25be58430e216170bf5d0afd699bb1395e6e3dd66e27dca3f35b3e00a5d14c64 answers_sha256=65110297559f4113d3da3bb8548c349a61b3bd0cffe0c03f7b0acb1cb0f53528 unknown_commands=0
2026-12-03 15:48:58 UTC  DONE  all conditions hold
```
