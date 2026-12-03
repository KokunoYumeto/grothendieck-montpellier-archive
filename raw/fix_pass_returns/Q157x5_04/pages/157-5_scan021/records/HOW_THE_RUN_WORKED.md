# How the run worked: Q157x5_04_157-5_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_04_157-5_021

Page: cote 157-5, scan 21. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:30:24 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=29
2026-12-03 15:31:43 UTC  CROP  P02 P02_c01.jpg scan_box=637,35,730,119 size=700x632
2026-12-03 15:31:43 UTC  CROP  P04 P04_c01.jpg scan_box=1444,63,1515,124 size=700x601
2026-12-03 15:31:43 UTC  CROP  P05 P05_c01.jpg scan_box=187,112,436,222 size=700x309 on=G02
2026-12-03 15:31:43 UTC  CROP  P06 P06_c01.jpg scan_box=460,258,985,386 size=700x171
2026-12-03 15:31:44 UTC  CROP  P06 P06_c02.jpg scan_box=898,178,1316,259 size=700x136
2026-12-03 15:31:44 UTC  CROP  P09 P09_c01.jpg scan_box=294,649,811,753 size=700x141
2026-12-03 15:31:44 UTC  CROP  P09 P09_c02.jpg scan_box=1012,513,1395,698 size=700x338
2026-12-03 15:31:44 UTC  CROP  P10 P10_c01.jpg scan_box=239,754,426,854 size=700x374
2026-12-03 15:31:45 UTC  CROP  P18 P18_c01.jpg scan_box=575,1057,792,1147 size=700x290
2026-12-03 15:31:45 UTC  CROP  P21 P21_c01.jpg scan_box=936,1348,1198,1467 size=700x318
2026-12-03 15:31:45 UTC  CROP  P22 P22_c01.jpg scan_box=267,1529,434,1640 size=700x465
2026-12-03 15:31:45 UTC  CROP  P24 P24_c01.jpg scan_box=881,1882,1231,1986 size=700x208
2026-12-03 15:32:52 UTC  READINGS  places=10 letters=10 seen_sha256=d4f9e598b502d3fd8bed971fe1cb82d9bf742a5b6bb5c40258cb85167b414548
2026-12-03 15:35:28 UTC  APPLY  places=10 changed=8 page_sha256=abaa56abd305d5f2b10f9a0c2e3d779723c62d7a221e09a84229e5b516e1bad5 answers_sha256=4c823c5752e2c465cd4baafc47c25a07169b92f3f39856ee1a87039101bfb16c unknown_commands=0
2026-12-03 15:35:29 UTC  DONE  all conditions hold
```
