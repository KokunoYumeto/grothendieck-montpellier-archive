# How the run worked: Q157x1_42_157-1_212

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_42_157-1_212

Page: cote 157-1, scan 212. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:00 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=15
2026-12-03 15:49:00 UTC  CROP  P01 P01_c01.jpg scan_box=680,62,1001,192 size=700x283
2026-12-03 15:49:01 UTC  CROP  P03 P03_c01.jpg scan_box=957,439,1583,530 size=700x102
2026-12-03 15:49:01 UTC  CROP  P03 P03_c02.jpg scan_box=309,559,625,683 size=700x275
2026-12-03 15:49:01 UTC  CROP  P05 P05_c01.jpg scan_box=639,958,824,1055 size=700x367
2026-12-03 15:49:02 UTC  CROP  P10 P10_c01.jpg scan_box=1151,1525,1369,1632 size=700x344
2026-12-03 15:49:02 UTC  CROP  P11 P11_c01.jpg scan_box=1469,1668,1658,1757 size=700x330
2026-12-03 15:49:02 UTC  CROP  P12 P12_c01.jpg scan_box=1283,1962,1660,2040 size=700x145
2026-12-03 15:49:02 UTC  CROP  P12 P12_c02.jpg scan_box=1300,2011,1660,2111 size=700x194
2026-12-03 15:49:03 UTC  CROP  P14 P14_c01.jpg scan_box=356,2261,671,2337 size=700x169
2026-12-03 15:49:03 UTC  CROP  P15 P15_c01.jpg scan_box=1296,2179,1661,2342 size=700x313
2026-12-03 15:50:17 UTC  CROP  X01 X01_c01.jpg scan_box=429,1070,696,1178 size=700x283 on=G03
2026-12-03 15:51:17 UTC  READINGS  places=8 letters=8 seen_sha256=8dbccda8b7b2f352629e782d48d6986a4e76943301764796c8b09e24143ca1ce
2026-12-03 15:53:51 UTC  APPLY  places=8 changed=7 page_sha256=6b2c70feecbb72c826d9476822c6c7445ebf57d8c220814307a9580c5f6aa13c answers_sha256=300436a24766b24350865a032b3c42cc9cdca5647063c3b9ecb6592dfcda1b15 unknown_commands=0
2026-12-03 15:53:51 UTC  DONE  all conditions hold
```
