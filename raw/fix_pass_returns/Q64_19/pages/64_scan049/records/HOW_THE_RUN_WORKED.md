# How the run worked: Q64_19_64_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_19_64_049

Page: cote 64, scan 49. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:26:58 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=25
2026-12-03 15:28:13 UTC  CROP  P02 P02_c01.jpg scan_box=906,100,1494,228 size=700x152
2026-12-03 15:28:13 UTC  CROP  P05 P05_c01.jpg scan_box=312,411,397,458 size=700x387
2026-12-03 15:28:13 UTC  CROP  P06 P06_c01.jpg scan_box=977,372,1058,427 size=700x475
2026-12-03 15:28:14 UTC  CROP  P08 P08_c01.jpg scan_box=1521,518,1655,598 size=700x418
2026-12-03 15:28:14 UTC  CROP  P12 P12_c01.jpg scan_box=568,1010,842,1103 size=700x238
2026-12-03 15:28:14 UTC  CROP  P14 P14_c01.jpg scan_box=508,1329,812,1431 size=700x235
2026-12-03 15:28:15 UTC  CROP  P15 P15_c01.jpg scan_box=894,1407,1213,1485 size=700x171
2026-12-03 15:28:15 UTC  CROP  P16 P16_c01.jpg scan_box=665,1829,776,1900 size=700x448
2026-12-03 15:28:15 UTC  CROP  P18 P18_c01.jpg scan_box=374,1902,975,2026 size=700x144
2026-12-03 15:28:16 UTC  CROP  P19 P19_c01.jpg scan_box=959,1878,1048,1955 size=700x606
2026-12-03 15:28:16 UTC  CROP  P20 P20_c01.jpg scan_box=981,1981,1224,2097 size=700x334
2026-12-03 15:28:16 UTC  CROP  P20 P20_c02.jpg scan_box=1265,1948,1490,2069 size=700x376
2026-12-03 15:28:16 UTC  CROP  P21 P21_c01.jpg scan_box=275,2132,595,2217 size=700x186
2026-12-03 15:28:17 UTC  CROP  P23 P23_c01.jpg scan_box=1141,2074,1230,2146 size=700x566
2026-12-03 15:28:17 UTC  CROP  P24 P24_c01.jpg scan_box=1258,2056,1513,2145 size=700x244
2026-12-03 15:28:17 UTC  CROP  P25 P25_c01.jpg scan_box=1572,2142,1663,2226 size=700x646
2026-12-03 15:29:33 UTC  READINGS  places=15 letters=28 seen_sha256=b0f99f9d13862725af61a2c51d7d762c792adac68d225ec26721439f3a62624e
2026-12-03 15:30:54 UTC  CROP  P25 P25_c02.jpg scan_box=1486,92,1586,171 size=700x553 on=G01
2026-12-03 15:30:54 UTC  CROP  P25 P25_c03.jpg scan_box=914,365,977,441 size=580x700 on=G01
2026-12-03 15:30:54 UTC  CROP  P21 P21_c02.jpg scan_box=532,2106,661,2200 size=700x510
2026-12-03 15:31:58 UTC  APPLY  places=15 changed=8 page_sha256=3e12f273a6b82fba8efeffefb2367e5055f7f3f7a9b82c6d4d09f986646b24c6 answers_sha256=44a8678866e85423fe47944ca6d859f548cb18605fd4d15eda8cea3d5cbb24ff unknown_commands=0
2026-12-03 15:31:58 UTC  DONE  all conditions hold
```
