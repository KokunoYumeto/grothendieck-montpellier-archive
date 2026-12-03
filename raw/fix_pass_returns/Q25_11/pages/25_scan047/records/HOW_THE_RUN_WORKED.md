# How the run worked: Q25_11_25_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_11_25_047

Page: cote 25, scan 47. Written by tools/done.py from out/progress.log, 2026-12-03 15:42:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 13 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:38:26 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=28
2026-12-03 15:38:54 UTC  CROP  P01 P01_c01.jpg scan_box=842,114,942,166 size=700x364
2026-12-03 15:38:54 UTC  CROP  P03 P03_c01.jpg scan_box=685,253,919,302 size=700x147
2026-12-03 15:38:54 UTC  CROP  P04 P04_c01.jpg scan_box=629,325,716,380 size=700x443 on=G01
2026-12-03 15:38:55 UTC  CROP  P06 P06_c01.jpg scan_box=1228,361,1677,415 size=700x84
2026-12-03 15:38:55 UTC  CROP  P07 P07_c01.jpg scan_box=449,413,549,467 size=700x378
2026-12-03 15:38:55 UTC  CROP  P09 P09_c01.jpg scan_box=819,551,911,602 size=700x388
2026-12-03 15:38:56 UTC  CROP  P12 P12_c01.jpg scan_box=1443,781,1531,831 size=700x398
2026-12-03 15:38:56 UTC  CROP  P14 P14_c01.jpg scan_box=434,924,550,979 size=700x332
2026-12-03 15:38:56 UTC  CROP  P15 P15_c01.jpg scan_box=1522,914,1623,973 size=700x409
2026-12-03 15:38:57 UTC  CROP  P16 P16_c01.jpg scan_box=478,1000,743,1056 size=700x148
2026-12-03 15:38:57 UTC  CROP  P17 P17_c01.jpg scan_box=714,1068,804,1120 size=700x404
2026-12-03 15:38:57 UTC  CROP  P18 P18_c01.jpg scan_box=1369,1292,1665,1352 size=700x142
2026-12-03 15:38:57 UTC  CROP  P19 P19_c01.jpg scan_box=240,1376,303,1430 size=700x600
2026-12-03 15:38:58 UTC  CROP  P24 P24_c01.jpg scan_box=619,1728,876,1784 size=700x153
2026-12-03 15:38:58 UTC  CROP  P28 P28_c01.jpg scan_box=1470,1866,1649,1921 size=700x215
2026-12-03 15:38:58 UTC  CROP  X01 X01_c01.jpg scan_box=898,586,1313,637 size=700x86 on=G02
2026-12-03 15:39:41 UTC  CROP  P06 P06_c02.jpg scan_box=234,358,882,421 size=700x68 on=G01
2026-12-03 15:40:17 UTC  READINGS  places=15 letters=15 seen_sha256=f7cb5ef51ddcd4b9f6ace5ab8524e87c4e8045537eff3ae1ffc57b698cd9bf1a
2026-12-03 15:41:36 UTC  CROP  X02 X02_c01.jpg scan_box=435,1154,561,1209 size=700x306 on=G04
2026-12-03 15:41:37 UTC  CROP  P02 P02_c01.jpg scan_box=1239,176,1353,231 size=700x338 on=G01
2026-12-03 15:42:49 UTC  APPLY  places=15 changed=18 page_sha256=83418bd4e410ff6880f0c6bbee1ebe190792a92c2eafb4ec2f0f00d190f8a200 answers_sha256=9c41f8e23f83d531d143a136792ccbb234820e307068cb70a40327833fe67d0e unknown_commands=0
2026-12-03 15:42:49 UTC  DONE  all conditions hold
```
