# How the run worked: Q157x5_73_157-5_369

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_73_157-5_369

Page: cote 157-5, scan 369. Written by tools/done.py from out/progress.log, 2026-12-03 18:04:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:39:20 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=22
2026-12-03 17:40:27 UTC  CROP  P05 P05_c01.jpg scan_box=426,222,766,304 size=700x169
2026-12-03 17:40:27 UTC  CROP  P08 P08_c01.jpg scan_box=231,514,634,660 size=700x254
2026-12-03 17:40:27 UTC  CROP  P12 P12_c01.jpg scan_box=1306,694,1574,799 size=700x274
2026-12-03 17:40:27 UTC  CROP  P15 P15_c01.jpg scan_box=685,1069,960,1177 size=700x275
2026-12-03 17:40:27 UTC  CROP  P17 P17_c01.jpg scan_box=1438,943,1666,1059 size=700x356
2026-12-03 17:40:27 UTC  CROP  P19 P19_c01.jpg scan_box=878,1095,1358,1208 size=700x165
2026-12-03 17:40:27 UTC  CROP  P19 P19_c02.jpg scan_box=1370,1057,1669,1163 size=700x248
2026-12-03 17:40:28 UTC  CROP  P20 P20_c01.jpg scan_box=9,986,268,1284 size=608x700
2026-12-03 17:40:28 UTC  CROP  P20 P20_c02.jpg scan_box=303,630,517,862 size=646x700
2026-12-03 17:42:08 UTC  READINGS  places=7 letters=7 seen_sha256=a890ef2a2ac2f533020420823939fde1f5bea49b3ea3926c87a915b2e77be74b
2026-12-03 17:43:17 UTC  CROP  X01 X01_c01.jpg scan_box=1418,479,1591,565 size=700x348 on=G02
2026-12-03 17:43:24 UTC  CROP  X02 X02_c01.jpg scan_box=728,865,915,951 size=700x322 on=G03
2026-12-03 17:43:32 UTC  CROP  X03 X03_c01.jpg scan_box=371,2049,515,2114 size=700x316 on=G04
2026-12-03 17:46:54 UTC  APPLY  places=7 changed=6 page_sha256=fb061513d875abd5a260d3503f2f48ec2907ff04d669bab86bae73301a5e1a33 answers_sha256=c91713ad00533f6ece743295772d934442bd4ed45469c2e98b63f1c9d2321159 unknown_commands=0
2026-12-03 17:46:54 UTC  DONE  all conditions hold
2026-12-03 18:04:56 UTC  DONE  all conditions hold
```
