# How the run worked: Q21_03_21_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_03_21_017

Page: cote 21, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 08:22:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:17:19 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=35
2026-12-03 08:19:17 UTC  CROP  P01 P01_c01.jpg scan_box=906,69,1304,165 size=700x169
2026-12-03 08:19:17 UTC  CROP  P03 P03_c01.jpg scan_box=1126,167,1278,248 size=700x373
2026-12-03 08:19:18 UTC  CROP  P05 P05_c01.jpg scan_box=653,262,730,327 size=700x591
2026-12-03 08:19:18 UTC  CROP  P06 P06_c01.jpg scan_box=821,255,1018,330 size=700x266
2026-12-03 08:19:18 UTC  CROP  P07 P07_c01.jpg scan_box=1211,255,1395,334 size=700x301
2026-12-03 08:19:18 UTC  CROP  P11 P11_c01.jpg scan_box=289,627,541,732 size=700x292
2026-12-03 08:19:18 UTC  CROP  P14 P14_c01.jpg scan_box=1354,845,1528,925 size=700x322
2026-12-03 08:19:18 UTC  CROP  P18 P18_c01.jpg scan_box=348,1286,718,1385 size=700x187
2026-12-03 08:19:19 UTC  CROP  P22 P22_c01.jpg scan_box=386,1608,561,1687 size=700x316
2026-12-03 08:19:19 UTC  CROP  P23 P23_c01.jpg scan_box=687,1602,770,1669 size=700x565
2026-12-03 08:19:19 UTC  CROP  P27 P27_c01.jpg scan_box=1604,1708,1671,1775 size=700x700
2026-12-03 08:19:19 UTC  CROP  P27 P27_c02.jpg scan_box=395,1804,547,1880 size=700x350
2026-12-03 08:19:19 UTC  CROP  P31 P31_c01.jpg scan_box=420,1958,731,2029 size=700x160
2026-12-03 08:19:20 UTC  CROP  P32 P32_c01.jpg scan_box=1105,1928,1376,1996 size=700x176
2026-12-03 08:19:20 UTC  CROP  P33 P33_c01.jpg scan_box=1425,1927,1570,2000 size=700x352
2026-12-03 08:19:20 UTC  CROP  P34 P34_c01.jpg scan_box=585,2007,651,2066 size=700x626
2026-12-03 08:19:20 UTC  CROP  P36 P36_c01.jpg scan_box=22,1533,333,1859 size=668x700 on=page.jpg
2026-12-03 08:20:29 UTC  READINGS  places=20 letters=40 seen_sha256=5a9d21392e4bcba92282590ddd9bedab16ebcbe958ed14846be2c17666944aae
2026-12-03 08:22:38 UTC  APPLY  places=20 changed=4 page_sha256=bff29a035c409d8da4121d8dcaf563f3faeca6c70f721ec61cc38ca176bbcbe4 answers_sha256=75ca2322ad85a1c89a2dbdd2c37a000cd836b98d065521d94a5d0bf3870d2760 unknown_commands=0
2026-12-03 08:22:38 UTC  DONE  all conditions hold
```
