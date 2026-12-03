# How the run worked: Q157x2_64_157-2_320

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_64_157-2_320

Page: cote 157-2, scan 320. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:33:06 UTC  PLACES  places=12 pictures=7 his=0 placed_by_map=19
2026-12-03 15:34:14 UTC  CROP  P01 P01_c01.jpg scan_box=744,81,1194,150 size=700x107
2026-12-03 15:34:15 UTC  CROP  P05 P05_c01.jpg scan_box=1277,802,1340,858 size=700x622
2026-12-03 15:34:15 UTC  CROP  P06 P06_c01.jpg scan_box=1455,784,1580,883 size=700x554
2026-12-03 15:34:15 UTC  CROP  P07 P07_c01.jpg scan_box=484,1216,844,1324 size=700x210
2026-12-03 15:34:16 UTC  CROP  P10 P10_c01.jpg scan_box=329,1583,451,1638 size=700x316 on=G06
2026-12-03 15:34:16 UTC  CROP  P11 P11_c01.jpg scan_box=749,1523,871,1585 size=700x356 on=G06
2026-12-03 15:34:16 UTC  CROP  P14 P14_c01.jpg scan_box=1490,1763,1613,1846 size=700x472
2026-12-03 15:34:17 UTC  CROP  P15 P15_c01.jpg scan_box=267,2133,451,2233 size=700x380
2026-12-03 15:34:17 UTC  CROP  P16 P16_c01.jpg scan_box=579,2079,890,2170 size=700x205
2026-12-03 15:34:17 UTC  CROP  P17 P17_c01.jpg scan_box=469,2196,790,2274 size=700x170
2026-12-03 15:34:17 UTC  CROP  P18 P18_c01.jpg scan_box=270,2276,375,2340 size=700x427
2026-12-03 15:34:18 UTC  CROP  P19 P19_c01.jpg scan_box=1346,2231,1550,2304 size=700x250
2026-12-03 15:35:42 UTC  READINGS  places=12 letters=12 seen_sha256=7a9d49691be938b861a052ac1db96c8f682bace171ed5fbc13d08b49d3bbe360
2026-12-03 15:36:26 UTC  CROP  X01 X01_c01.jpg scan_box=271,1746,364,1820 size=700x557 on=G06
2026-12-03 15:36:26 UTC  CROP  X02 X02_c01.jpg scan_box=1197,1969,1550,2048 size=700x157 on=G07
2026-12-03 15:38:31 UTC  APPLY  places=12 changed=10 page_sha256=36f25db77e6ea81123768c76fa6e7ab5b2994c3394164a71751dc8552f71028f answers_sha256=c52fd03bf45fb0ff3c983b0d625dc19c74c6f5f0d4a105b924a7d2023e57a64d unknown_commands=0
2026-12-03 15:38:31 UTC  DONE  all conditions hold
2026-12-03 15:56:31 UTC  DONE  all conditions hold
```
