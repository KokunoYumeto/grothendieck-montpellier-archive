# How the run worked: Q157x5_50_157-5_251

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_50_157-5_251

Page: cote 157-5, scan 251. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:21:55 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=36
2026-12-03 15:22:51 UTC  CROP  P01 P01_c01.jpg scan_box=437,126,833,288 size=700x286
2026-12-03 15:22:52 UTC  CROP  P02 P02_c01.jpg scan_box=831,286,983,368 size=700x378
2026-12-03 15:22:53 UTC  CROP  P04 P04_c01.jpg scan_box=479,402,643,480 size=700x333
2026-12-03 15:22:53 UTC  CROP  P05 P05_c01.jpg scan_box=580,475,745,562 size=700x369
2026-12-03 15:22:54 UTC  CROP  P05 P05_c02.jpg scan_box=878,442,1024,541 size=700x475
2026-12-03 15:22:55 UTC  CROP  P08 P08_c01.jpg scan_box=655,743,950,846 size=700x244
2026-12-03 15:22:56 UTC  CROP  P18 P18_c01.jpg scan_box=506,1565,628,1627 size=700x356
2026-12-03 15:22:57 UTC  CROP  P20 P20_c01.jpg scan_box=1122,1499,1213,1564 size=700x500
2026-12-03 15:22:58 UTC  CROP  P21 P21_c01.jpg scan_box=1370,1483,1579,1547 size=700x214
2026-12-03 15:22:59 UTC  CROP  P27 P27_c01.jpg scan_box=295,1808,628,1902 size=700x198
2026-12-03 15:23:00 UTC  CROP  P29 P29_c01.jpg scan_box=607,1964,858,2056 size=700x257
2026-12-03 15:23:00 UTC  CROP  P30 P30_c01.jpg scan_box=914,1936,1192,2009 size=700x184
2026-12-03 15:23:02 UTC  CROP  P31 P31_c01.jpg scan_box=315,2017,1011,2150 size=700x134
2026-12-03 15:23:03 UTC  CROP  P33 P33_c01.jpg scan_box=919,2073,1175,2157 size=700x230
2026-12-03 15:23:04 UTC  CROP  P36 P36_c01.jpg scan_box=1269,2220,1563,2307 size=700x207
2026-12-03 15:24:05 UTC  READINGS  places=14 letters=14 seen_sha256=7195c98044567d58b395af0f26e003b65a1b81ca7b5e77d76f6172915eaf84d6
2026-12-03 15:25:50 UTC  CROP  P31 P31_c02.jpg scan_box=1011,1991,1270,2086 size=700x257
2026-12-03 15:25:51 UTC  CROP  P34 P34_c01.jpg scan_box=864,2155,1353,2258 size=700x147 on=G03
2026-12-03 15:27:19 UTC  APPLY  places=14 changed=9 page_sha256=1f3dc4f5f1d9c98761b1a6507fbf63ed202d573e47a7c1fa1cc1db3f3c140489 answers_sha256=e1290a2e2afd37f81ba445e19ba81e31a44d837bb6f9e079612b06bc4deaf7ac unknown_commands=0
2026-12-03 15:27:20 UTC  DONE  all conditions hold
```
