# How the run worked: Q157x2_83_157-2_416

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_83_157-2_416

Page: cote 157-2, scan 416. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:33:40 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=14
2026-12-03 15:34:34 UTC  CROP  P01 P01_c01.jpg scan_box=256,130,501,210 size=700x229
2026-12-03 15:34:35 UTC  CROP  P02 P02_c01.jpg scan_box=1144,270,1483,364 size=700x194
2026-12-03 15:34:35 UTC  CROP  P03 P03_c01.jpg scan_box=790,403,1112,494 size=700x198
2026-12-03 15:34:35 UTC  CROP  P04 P04_c01.jpg scan_box=590,598,788,755 size=700x555
2026-12-03 15:34:36 UTC  CROP  P04 P04_c02.jpg scan_box=815,610,1007,708 size=700x357
2026-12-03 15:34:36 UTC  CROP  P04 P04_c03.jpg scan_box=1024,586,1231,733 size=700x497
2026-12-03 15:34:36 UTC  CROP  P05 P05_c01.jpg scan_box=986,749,1167,845 size=700x371
2026-12-03 15:34:37 UTC  CROP  P06 P06_c01.jpg scan_box=640,977,829,1106 size=700x478
2026-12-03 15:34:37 UTC  CROP  P06 P06_c02.jpg scan_box=1030,956,1199,1077 size=700x501
2026-12-03 15:34:37 UTC  CROP  P06 P06_c03.jpg scan_box=819,977,1000,1065 size=700x340
2026-12-03 15:34:38 UTC  CROP  P07 P07_c01.jpg scan_box=1111,1099,1506,1186 size=700x154
2026-12-03 15:34:38 UTC  CROP  P08 P08_c01.jpg scan_box=735,1249,845,1311 size=700x395
2026-12-03 15:34:39 UTC  CROP  P10 P10_c01.jpg scan_box=1062,1754,1218,1841 size=700x390
2026-12-03 15:34:39 UTC  CROP  P11 P11_c01.jpg scan_box=560,1875,793,2038 size=700x490
2026-12-03 15:34:40 UTC  CROP  P11 P11_c02.jpg scan_box=1143,1854,1314,2022 size=700x688
2026-12-03 15:34:40 UTC  CROP  P14 P14_c01.jpg scan_box=1265,2192,1635,2320 size=700x242
2026-12-03 15:36:43 UTC  READINGS  places=11 letters=11 seen_sha256=2090ada8b9f48a993dd6c2c8dfa7f62fca0cd6aec382e9ceea0c0e6e839aa5e2
2026-12-03 15:38:44 UTC  CROP  X01 X01_c01.jpg scan_box=616,2125,785,2236 size=700x460 on=G05
2026-12-03 15:40:01 UTC  APPLY  places=11 changed=12 page_sha256=f03df968f7aa3a99decc763650e042b54519ad70314da76c0a921dfbbe680b0d answers_sha256=b59f7fa17c13d7bd22eacced5728616c4262610804e3c2f221781673404540ee unknown_commands=0
2026-12-03 15:40:01 UTC  DONE  all conditions hold
2026-12-03 16:00:57 UTC  DONE  all conditions hold
```
