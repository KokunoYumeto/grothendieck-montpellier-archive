# How the run worked: Q157x2_47_157-2_237

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_47_157-2_237

Page: cote 157-2, scan 237. Written by tools/done.py from out/progress.log, 2026-12-03 16:30:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:08:29 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=28
2026-12-03 16:10:32 UTC  CROP  P02 P02_c01.jpg scan_box=708,166,816,244 size=700x506
2026-12-03 16:10:32 UTC  CROP  P04 P04_c01.jpg scan_box=799,253,987,324 size=700x264
2026-12-03 16:10:33 UTC  CROP  P08 P08_c01.jpg scan_box=425,630,559,719 size=700x465
2026-12-03 16:10:33 UTC  CROP  P11 P11_c01.jpg scan_box=357,968,670,1024 size=700x125
2026-12-03 16:10:34 UTC  CROP  P13 P13_c01.jpg scan_box=378,1231,478,1287 size=700x392
2026-12-03 16:10:34 UTC  CROP  P24 P24_c01.jpg scan_box=297,1930,428,1998 size=700x363 on=G06
2026-12-03 16:10:35 UTC  CROP  P25 P25_c01.jpg scan_box=447,1905,867,1985 size=700x133
2026-12-03 16:10:35 UTC  CROP  P26 P26_c01.jpg scan_box=934,1898,1260,1974 size=700x163
2026-12-03 16:10:36 UTC  CROP  P27 P27_c01.jpg scan_box=1444,1974,1562,2035 size=700x362
2026-12-03 16:10:36 UTC  CROP  P28 P28_c01.jpg scan_box=936,2143,1027,2217 size=700x569
2026-12-03 16:10:37 UTC  CROP  P30 P30_c01.jpg scan_box=106,1631,422,1940 size=700x684
2026-12-03 16:10:37 UTC  CROP  P30 P30_c02.jpg scan_box=19,1809,458,2276 size=658x700 on=page.jpg
2026-12-03 16:10:38 UTC  CROP  P30 P30_c03.jpg scan_box=271,1295,610,1726 size=551x700 on=page.jpg
2026-12-03 16:12:57 UTC  READINGS  places=11 letters=11 seen_sha256=8aa446842e0f2b5aaed52bc87198fa7d0e7e4d187ccfd2611cfeb770ba30b592
2026-12-03 16:18:52 UTC  CROP  X01 X01_c01.jpg scan_box=771,876,849,944 size=700x610 on=G03
2026-12-03 16:20:47 UTC  APPLY  places=11 changed=10 page_sha256=2c20a10c62ecb15d0c388028e93d5a3a01a31b7c63a804eb69326b901f66d249 answers_sha256=81dd8fc92c9fba9a862b43c7ab599afa7ab729dfabbf518372b867fa5ca5301f unknown_commands=0
2026-12-03 16:20:47 UTC  DONE  all conditions hold
2026-12-03 16:30:52 UTC  DONE  all conditions hold
```
