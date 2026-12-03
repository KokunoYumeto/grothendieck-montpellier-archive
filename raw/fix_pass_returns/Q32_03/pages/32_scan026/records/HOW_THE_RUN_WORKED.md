# How the run worked: Q32_03_32_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q32_03_32_026

Page: cote 32, scan 26. Written by tools/done.py from out/progress.log, 2026-12-03 16:14:28 UTC.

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
| a letter | 9 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:01:31 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=32
2026-12-03 16:03:10 UTC  CROP  P02 P02_c01.jpg scan_box=454,54,600,125 size=700x340
2026-12-03 16:03:10 UTC  CROP  P06 P06_c01.jpg scan_box=700,114,915,192 size=700x254
2026-12-03 16:03:10 UTC  CROP  P09 P09_c01.jpg scan_box=404,288,775,353 size=700x123
2026-12-03 16:03:11 UTC  CROP  P11 P11_c01.jpg scan_box=1102,291,1557,369 size=700x120
2026-12-03 16:03:11 UTC  CROP  P23 P23_c01.jpg scan_box=947,1237,1422,1297 size=700x88 on=G04
2026-12-03 16:03:11 UTC  CROP  P23 P23_c02.jpg scan_box=1279,1155,1569,1218 size=700x152 on=G04
2026-12-03 16:03:11 UTC  CROP  P24 P24_c01.jpg scan_box=937,573,1265,641 size=700x145 on=G03
2026-12-03 16:03:11 UTC  CROP  P25 P25_c01.jpg scan_box=1091,607,1256,662 size=700x233 on=G03
2026-12-03 16:03:12 UTC  CROP  P26 P26_c01.jpg scan_box=645,678,834,747 size=700x256 on=G03
2026-12-03 16:03:12 UTC  CROP  P27 P27_c01.jpg scan_box=1329,681,1585,747 size=700x180 on=G03
2026-12-03 16:03:12 UTC  CROP  P28 P28_c01.jpg scan_box=1071,752,1327,825 size=700x200 on=G03
2026-12-03 16:03:12 UTC  CROP  P29 P29_c01.jpg scan_box=543,838,795,906 size=700x189 on=G03
2026-12-03 16:03:12 UTC  CROP  P30 P30_c01.jpg scan_box=846,920,906,984 size=656x700
2026-12-03 16:03:13 UTC  CROP  P31 P31_c01.jpg scan_box=1028,919,1102,982 size=700x596
2026-12-03 16:03:13 UTC  CROP  P32 P32_c01.jpg scan_box=1144,914,1547,988 size=700x129
2026-12-03 16:04:40 UTC  READINGS  places=14 letters=27 seen_sha256=2e1671ed22b334328003150222e32cfe85850ea2ab25bce0e63ff675c46bb6ae
2026-12-03 16:05:51 UTC  CROP  P23 P23_c03.jpg scan_box=1032,1243,1148,1291 size=700x290 on=G04
2026-12-03 16:05:51 UTC  CROP  P06 P06_c02.jpg scan_box=1259,111,1377,181 size=700x415
2026-12-03 16:08:21 UTC  APPLY  places=14 changed=4 page_sha256=c2690935e48edbb96db36bbbee9914f19d855e4a102d114b21f3e8d8381aeccc answers_sha256=344dadcb2729db8236749773fd81c163cada1dda5f70a274fe974e00c8cc2c1d unknown_commands=0
2026-12-03 16:08:21 UTC  DONE  all conditions hold
2026-12-03 16:14:28 UTC  DONE  all conditions hold
```
