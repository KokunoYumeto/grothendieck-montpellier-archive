# How the run worked: Q157x2_05_157-2_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_05_157-2_025

Page: cote 157-2, scan 25. Written by tools/done.py from out/progress.log, 2026-12-03 18:57:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 13 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:45:35 UTC  PLACES  places=5 pictures=6 his=0 placed_by_map=12
2026-12-03 18:46:16 UTC  CROP  P01 P01_c01.jpg scan_box=227,183,334,247 size=700x419
2026-12-03 18:46:16 UTC  CROP  P03 P03_c01.jpg scan_box=385,446,632,566 size=700x340
2026-12-03 18:46:16 UTC  CROP  P04 P04_c01.jpg scan_box=1385,449,1625,517 size=700x198
2026-12-03 18:46:16 UTC  CROP  P07 P07_c01.jpg scan_box=624,711,865,789 size=700x227
2026-12-03 18:46:16 UTC  CROP  P12 P12_c01.jpg scan_box=959,2167,1220,2268 size=700x271
2026-12-03 18:46:59 UTC  READINGS  places=5 letters=5 seen_sha256=d66a14360df704457f8d932da214afc6d1c82374c671d383356288057fdaaf93
2026-12-03 18:48:53 UTC  CROP  X01 X01_c01.jpg scan_box=627,807,792,895 size=700x373 on=G03
2026-12-03 18:48:53 UTC  CROP  X02 X02_c01.jpg scan_box=501,1430,601,1492 size=700x434 on=G04
2026-12-03 18:48:53 UTC  CROP  X03 X03_c01.jpg scan_box=948,1407,1047,1464 size=700x403 on=G04
2026-12-03 18:48:53 UTC  CROP  X04 X04_c01.jpg scan_box=752,1627,984,1723 size=700x290 on=G04
2026-12-03 18:48:53 UTC  CROP  X05 X05_c01.jpg scan_box=597,1714,881,1835 size=700x298 on=page.jpg
2026-12-03 18:48:53 UTC  CROP  X06 X06_c01.jpg scan_box=590,2253,770,2332 size=700x307 on=G06
2026-12-03 18:48:54 UTC  CROP  X07 X07_c01.jpg scan_box=960,1702,1184,1819 size=700x366 on=page.jpg
2026-12-03 18:48:54 UTC  CROP  X08 X08_c01.jpg scan_box=1406,581,1569,650 size=700x296 on=G02
2026-12-03 18:48:54 UTC  CROP  X09 X09_c01.jpg scan_box=349,1852,651,1930 size=700x181 on=G05
2026-12-03 18:48:54 UTC  CROP  X10 X10_c01.jpg scan_box=993,884,1174,991 size=700x414 on=G03
2026-12-03 18:50:06 UTC  APPLY  places=5 changed=15 page_sha256=e75072f7c2f4b59ad674beecc6db4b3d467e721f9648713342bdb8006f3c9875 answers_sha256=b6bd83ae2e65f1fe296b587153e306cfb6d188c8ef9aefda78847ba5b827623a unknown_commands=0
2026-12-03 18:50:06 UTC  DONE-NOT-YET  3 missing
2026-12-03 18:50:19 UTC  CROP  P06 P06_c01.jpg scan_box=1406,581,1569,650 size=700x296 on=G02
2026-12-03 18:50:19 UTC  CROP  P08 P08_c01.jpg scan_box=993,884,1174,991 size=700x414 on=G03
2026-12-03 18:50:19 UTC  CROP  P11 P11_c01.jpg scan_box=349,1852,651,1930 size=700x181 on=G05
2026-12-03 18:50:26 UTC  APPLY  places=5 changed=15 page_sha256=e75072f7c2f4b59ad674beecc6db4b3d467e721f9648713342bdb8006f3c9875 answers_sha256=b6bd83ae2e65f1fe296b587153e306cfb6d188c8ef9aefda78847ba5b827623a unknown_commands=0
2026-12-03 18:50:27 UTC  DONE  all conditions hold
2026-12-03 18:57:26 UTC  DONE  all conditions hold
```
