# How the run worked: Q157x5_58_157-5_293

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_58_157-5_293

Page: cote 157-5, scan 293. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: P29 (none (G04 x0.85)).

## The log

```
2026-12-03 15:38:08 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=29
2026-12-03 15:39:21 UTC  CROP  P02 P02_c01.jpg scan_box=202,151,467,252 size=700x267
2026-12-03 15:39:21 UTC  CROP  P04 P04_c01.jpg scan_box=785,219,1014,315 size=700x293
2026-12-03 15:39:22 UTC  CROP  P08 P08_c01.jpg scan_box=943,427,1202,502 size=700x203
2026-12-03 15:39:22 UTC  CROP  P09 P09_c01.jpg scan_box=848,529,942,579 size=700x372
2026-12-03 15:39:22 UTC  CROP  P12 P12_c01.jpg scan_box=770,628,932,721 size=700x402
2026-12-03 15:39:22 UTC  CROP  P13 P13_c01.jpg scan_box=1137,706,1231,788 size=700x611
2026-12-03 15:39:23 UTC  CROP  P17 P17_c01.jpg scan_box=1083,977,1278,1096 size=700x427
2026-12-03 15:39:23 UTC  CROP  P20 P20_c01.jpg scan_box=605,1316,759,1453 size=700x623
2026-12-03 15:39:23 UTC  CROP  P23 P23_c01.jpg scan_box=965,1458,1077,1523 size=700x406 on=G03
2026-12-03 15:39:23 UTC  CROP  P24 P24_c01.jpg scan_box=499,1544,736,1696 size=700x449 on=G03
2026-12-03 15:39:24 UTC  CROP  P24 P24_c02.jpg scan_box=798,1535,996,1650 size=700x407 on=G03
2026-12-03 15:39:24 UTC  CROP  P24 P24_c03.jpg scan_box=997,1494,1290,1662 size=700x401 on=G03
2026-12-03 15:39:24 UTC  CROP  P25 P25_c01.jpg scan_box=926,1754,1142,1917 size=700x528 on=G04
2026-12-03 15:39:24 UTC  CROP  P25 P25_c02.jpg scan_box=1431,1880,1683,2000 size=700x333 on=page.jpg
2026-12-03 15:39:25 UTC  CROP  P26 P26_c01.jpg scan_box=1214,1910,1364,1981 size=700x331
2026-12-03 15:39:25 UTC  CROP  P27 P27_c01.jpg scan_box=735,2033,878,2159 size=700x617
2026-12-03 15:39:25 UTC  CROP  P27 P27_c02.jpg scan_box=1154,1921,1445,2084 size=700x392
2026-12-03 15:41:13 UTC  READINGS  places=14 letters=14 seen_sha256=269d8103424bd2a6d75a1786d24e3c80aabf1b87ec4107d2eb632051a0a5bc33
2026-12-03 15:44:00 UTC  APPLY  places=14 changed=11 page_sha256=8fadc95595970b0d6943866082d3a1d8ba8729d06096aacac20158b74e000ec9 answers_sha256=e94956a50938100f5cccff62a52096d2eba37b8083ffb26a6a2d5da7e92903f0 unknown_commands=0
2026-12-03 15:44:00 UTC  DONE  all conditions hold
2026-12-03 16:01:53 UTC  DONE  all conditions hold
```
