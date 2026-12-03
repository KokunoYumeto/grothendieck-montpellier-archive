# How the run worked: Q157x1_53_157-1_266

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_53_157-1_266

Page: cote 157-1, scan 266. Written by tools/done.py from out/progress.log, 2026-12-03 18:50:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:34:19 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=17
2026-12-03 18:34:52 UTC  CROP  P01 P01_c01.jpg scan_box=373,188,771,268 size=700x141
2026-12-03 18:34:52 UTC  CROP  P02 P02_c01.jpg scan_box=1428,278,1675,383 size=700x298
2026-12-03 18:34:52 UTC  CROP  P03 P03_c01.jpg scan_box=370,364,488,458 size=700x558
2026-12-03 18:34:52 UTC  CROP  P04 P04_c01.jpg scan_box=760,479,1000,563 size=700x245
2026-12-03 18:34:53 UTC  CROP  P06 P06_c01.jpg scan_box=632,799,983,887 size=700x175
2026-12-03 18:34:53 UTC  CROP  P06 P06_c02.jpg scan_box=629,899,904,990 size=700x232
2026-12-03 18:34:53 UTC  CROP  P08 P08_c01.jpg scan_box=1165,1095,1501,1192 size=700x202
2026-12-03 18:34:53 UTC  CROP  P10 P10_c01.jpg scan_box=671,1271,1060,1384 size=700x203
2026-12-03 18:34:53 UTC  CROP  P10 P10_c02.jpg scan_box=1399,1205,1676,1378 size=700x437
2026-12-03 18:34:53 UTC  CROP  P13 P13_c01.jpg scan_box=1240,1752,1355,1825 size=700x444
2026-12-03 18:34:54 UTC  CROP  P15 P15_c01.jpg scan_box=914,1965,1106,2041 size=700x277
2026-12-03 18:35:35 UTC  READINGS  places=9 letters=9 seen_sha256=a23aa2cfdcc9b71b03c62c80837dbe54d3f771d049a0c093c4e698906a4ac76d
2026-12-03 18:36:12 UTC  CROP  X01 X01_c01.jpg scan_box=741,1397,1032,1478 size=700x195 on=G03
2026-12-03 18:36:12 UTC  CROP  X02 X02_c01.jpg scan_box=214,588,568,679 size=700x180 on=G01
2026-12-03 18:37:58 UTC  APPLY  places=9 changed=9 page_sha256=85f469863c1164dafb7ac3cf0e4d53c742d80470d243c872a5d4d8f10144ea9e answers_sha256=99998f013ae97d0241bc1fbc4cd85adc2565b0381a0e3b63bc29e606a48630e4 unknown_commands=0
2026-12-03 18:37:58 UTC  DONE  all conditions hold
2026-12-03 18:50:32 UTC  DONE  all conditions hold
```
