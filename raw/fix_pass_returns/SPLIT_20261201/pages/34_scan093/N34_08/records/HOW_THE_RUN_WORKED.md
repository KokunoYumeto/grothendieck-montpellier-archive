# How the run worked: N34_08_34_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_08_34_093

Page: cote 34, scan 93. Written by tools/done.py from out/progress.log, 2026-12-01 18:06:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:53:46 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=16
2026-12-01 17:54:37 UTC  CROP  P01 P01_c01.jpg scan_box=283,127,593,192 size=700x147
2026-12-01 17:54:37 UTC  CROP  P02 P02_c01.jpg scan_box=985,190,1077,228 size=700x289
2026-12-01 17:54:38 UTC  CROP  P09 P09_c01.jpg scan_box=1097,477,1476,560 size=700x153
2026-12-01 17:54:38 UTC  CROP  P12 P12_c01.jpg scan_box=1118,628,1198,693 size=700x569
2026-12-01 17:54:38 UTC  CROP  P13 P13_c01.jpg scan_box=777,708,898,774 size=700x382
2026-12-01 17:54:38 UTC  CROP  P17 P17_c01.jpg scan_box=489,997,720,1061 size=700x194 on=G03
2026-12-01 17:54:38 UTC  CROP  P21 P21_c01.jpg scan_box=185,490,405,633 size=700x455 on=G02
2026-12-01 17:54:39 UTC  CROP  P21 P21_c02.jpg scan_box=383,484,665,629 size=700x360 on=G02
2026-12-01 17:54:39 UTC  CROP  P21 P21_c03.jpg scan_box=198,626,595,810 size=700x324 on=G02
2026-12-01 17:54:39 UTC  CROP  P23 P23_c01.jpg scan_box=320,1151,528,1310 size=700x535
2026-12-01 17:54:39 UTC  CROP  P24 P24_c01.jpg scan_box=1019,1317,1117,1405 size=700x629
2026-12-01 17:54:39 UTC  CROP  P26 P26_c01.jpg scan_box=709,1609,1070,1715 size=700x206
2026-12-01 17:54:39 UTC  CROP  P26 P26_c02.jpg scan_box=1213,1813,1339,1922 size=700x606
2026-12-01 17:55:55 UTC  READINGS  places=10 letters=17 seen_sha256=b38bf92d2751d4626d9bd5c461586cafb93480865a310a627ddd20821aebecdc
2026-12-01 17:56:13 UTC  CROP  P01 P01_c02.jpg scan_box=664,67,884,115 size=700x153
2026-12-01 17:56:14 UTC  CROP  P01 P01_c03.jpg scan_box=502,139,572,181 size=700x420
2026-12-01 17:56:14 UTC  CROP  P12 P12_c02.jpg scan_box=757,1080,830,1150 size=700x671 on=G03
2026-12-01 17:57:38 UTC  APPLY  places=10 changed=5 page_sha256=cd569b282703803904155eb6e563ca37934acf22c9d1176b78fcfb041c6c782b answers_sha256=b1718c393b7778467ebbea2ea4e44b5dfbf1d49416eee4d494a668ecfc6fbae7 unknown_commands=0
2026-12-01 17:57:39 UTC  DONE  all conditions hold
2026-12-01 18:06:58 UTC  DONE  all conditions hold
```
