# How the run worked: Q157x2_34_157-2_172

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_34_157-2_172

Page: cote 157-2, scan 172. Written by tools/done.py from out/progress.log, 2026-12-03 16:10:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:59:57 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=18
2026-12-03 16:01:05 UTC  CROP  P01 P01_c01.jpg scan_box=755,211,985,268 size=700x173
2026-12-03 16:01:06 UTC  CROP  P03 P03_c01.jpg scan_box=418,705,678,770 size=700x175
2026-12-03 16:01:06 UTC  CROP  P05 P05_c01.jpg scan_box=937,791,1040,840 size=700x333
2026-12-03 16:01:06 UTC  CROP  P06 P06_c01.jpg scan_box=634,828,836,919 size=700x315
2026-12-03 16:01:06 UTC  CROP  P07 P07_c01.jpg scan_box=847,1229,1159,1297 size=700x153
2026-12-03 16:01:07 UTC  CROP  P08 P08_c01.jpg scan_box=1346,1288,1437,1364 size=700x585
2026-12-03 16:01:07 UTC  CROP  P15 P15_c01.jpg scan_box=446,2028,745,2104 size=700x178
2026-12-03 16:01:07 UTC  CROP  P16 P16_c01.jpg scan_box=677,2067,921,2184 size=700x336
2026-12-03 16:01:07 UTC  CROP  P16 P16_c02.jpg scan_box=1020,2035,1257,2152 size=700x346
2026-12-03 16:01:07 UTC  CROP  P18 P18_c01.jpg scan_box=1188,2207,1383,2305 size=700x352 on=G05
2026-12-03 16:03:20 UTC  READINGS  places=8 letters=8 seen_sha256=03c800ec064298d51396524990fd2f1f0c02304af3ed556a96337d213487cbb2
2026-12-03 16:06:37 UTC  CROP  X01 X01_c01.jpg scan_box=1209,510,1285,555 size=700x414 on=G02
2026-12-03 16:06:37 UTC  CROP  X02 X02_c01.jpg scan_box=1452,1811,1549,1874 size=700x455 on=G05
2026-12-03 16:06:38 UTC  CROP  X03 X03_c01.jpg scan_box=513,1926,691,1984 size=700x228 on=G05
2026-12-03 16:10:05 UTC  APPLY  places=8 changed=9 page_sha256=4318ca87dc7c83ca78a570cf5afa0eab21b1b1f87d38d7585ee5804669d85697 answers_sha256=30ef0ce41c3358fdf820b9162cc507c00e23d937309743f1db3a2e19f4d47e8c unknown_commands=0
2026-12-03 16:10:06 UTC  DONE  all conditions hold
2026-12-03 16:10:52 UTC  DONE  all conditions hold
```
