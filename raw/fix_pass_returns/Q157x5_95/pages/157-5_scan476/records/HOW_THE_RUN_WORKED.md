# How the run worked: Q157x5_95_157-5_476

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_95_157-5_476

Page: cote 157-5, scan 476. Written by tools/done.py from out/progress.log, 2026-12-03 15:46:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:02 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=11
2026-12-03 15:42:37 UTC  CROP  P01 P01_c01.jpg scan_box=1021,298,1229,397 size=700x333
2026-12-03 15:42:37 UTC  CROP  P01 P01_c02.jpg scan_box=1223,270,1473,366 size=700x269
2026-12-03 15:42:38 UTC  CROP  P03 P03_c01.jpg scan_box=1354,463,1528,543 size=700x322
2026-12-03 15:42:38 UTC  CROP  P04 P04_c01.jpg scan_box=439,627,558,691 size=700x376
2026-12-03 15:42:38 UTC  CROP  P05 P05_c01.jpg scan_box=926,1667,995,1738 size=680x700
2026-12-03 15:42:39 UTC  CROP  P06 P06_c01.jpg scan_box=1186,1706,1329,1816 size=700x538
2026-12-03 15:42:39 UTC  CROP  P07 P07_c01.jpg scan_box=288,2021,814,2173 size=700x202
2026-12-03 15:42:39 UTC  CROP  P08 P08_c01.jpg scan_box=1462,1956,1666,2077 size=700x415
2026-12-03 15:42:40 UTC  CROP  P09 P09_c01.jpg scan_box=276,2167,564,2304 size=700x333
2026-12-03 15:42:40 UTC  CROP  P10 P10_c01.jpg scan_box=696,2117,1086,2259 size=700x255
2026-12-03 15:42:40 UTC  CROP  P11 P11_c01.jpg scan_box=1063,2134,1663,2265 size=700x153
2026-12-03 15:43:54 UTC  READINGS  places=10 letters=10 seen_sha256=0acf6e993051d75faf34597eff275c61cfbf588155b00a2de983a2f656d4b62e
2026-12-03 15:45:21 UTC  CROP  P01 P01_c03.jpg scan_box=285,207,379,302 size=693x700
2026-12-03 15:45:21 UTC  CROP  P10 P10_c02.jpg scan_box=877,2132,1004,2247 size=700x634
2026-12-03 15:46:30 UTC  APPLY  places=10 changed=8 page_sha256=ae8ca5e25810b1506853ad79fb1f90018224c6814c2823792531af4eed213301 answers_sha256=b4449e37895a9c035cf3507c9710cf2b73f30e631f973e4257606b208a22adc6 unknown_commands=0
2026-12-03 15:46:30 UTC  DONE  all conditions hold
```
