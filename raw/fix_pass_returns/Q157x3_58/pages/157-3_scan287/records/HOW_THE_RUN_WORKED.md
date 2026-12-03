# How the run worked: Q157x3_58_157-3_287

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_58_157-3_287

Page: cote 157-3, scan 287. Written by tools/done.py from out/progress.log, 2026-12-03 20:15:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:07:57 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=12
2026-12-03 20:08:10 UTC  CROP  P02 P02_c01.jpg scan_box=1207,117,1338,199 size=700x438
2026-12-03 20:08:10 UTC  CROP  P03 P03_c01.jpg scan_box=1325,118,1428,201 size=700x564
2026-12-03 20:08:10 UTC  CROP  P04 P04_c01.jpg scan_box=235,283,488,396 size=700x313
2026-12-03 20:08:10 UTC  CROP  P05 P05_c01.jpg scan_box=532,417,1028,531 size=700x161
2026-12-03 20:08:10 UTC  CROP  P05 P05_c02.jpg scan_box=541,538,1049,724 size=700x256
2026-12-03 20:08:10 UTC  CROP  P06 P06_c01.jpg scan_box=1056,715,1272,786 size=700x230
2026-12-03 20:08:11 UTC  CROP  P07 P07_c01.jpg scan_box=525,941,1097,1049 size=700x132
2026-12-03 20:08:11 UTC  CROP  P07 P07_c02.jpg scan_box=500,1144,1070,1443 size=700x367
2026-12-03 20:08:11 UTC  CROP  P07 P07_c03.jpg scan_box=529,1458,1139,1670 size=700x243
2026-12-03 20:08:11 UTC  CROP  P09 P09_c01.jpg scan_box=1226,1894,1452,2007 size=700x350
2026-12-03 20:08:11 UTC  CROP  P12 P12_c01.jpg scan_box=1453,2207,1644,2324 size=700x429
2026-12-03 20:08:36 UTC  READINGS  places=8 letters=8 seen_sha256=64e644998eab887ea3df933aba940b5765beddf4aa8906050ba3becd530ca40b
2026-12-03 20:08:41 UTC  CROP  X01 X01_c01.jpg scan_box=709,194,896,265 size=700x266 on=G02
2026-12-03 20:08:41 UTC  CROP  X02 X02_c01.jpg scan_box=782,1923,933,2016 size=700x431 on=G04
2026-12-03 20:08:41 UTC  CROP  X03 X03_c01.jpg scan_box=648,2257,780,2337 size=700x424 on=G04
2026-12-03 20:09:21 UTC  APPLY  places=8 changed=4 page_sha256=a4e429f2c02c357c9f978d543c9a158fa97e145f96730c397c45df9ac87a7c72 answers_sha256=d324bf1342b3108457235e06315db4d5b91ec9f0c246b4042317be2a3b0d1251 unknown_commands=0
2026-12-03 20:09:21 UTC  DONE  all conditions hold
2026-12-03 20:15:22 UTC  DONE  all conditions hold
```
