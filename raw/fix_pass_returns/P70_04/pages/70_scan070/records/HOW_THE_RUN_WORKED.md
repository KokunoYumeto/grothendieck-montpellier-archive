# How the run worked: P70_04_70_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_04_70_070

Page: cote 70, scan 70. Written by tools/done.py from out/progress.log, 2026-12-01 18:36:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:30:12 UTC  PLACES  places=24 pictures=7 his=0 placed_by_map=26
2026-12-01 18:31:10 UTC  CROP  P01 P01_c01.jpg scan_box=922,45,1246,138 size=700x201
2026-12-01 18:31:10 UTC  CROP  P04 P04_c01.jpg scan_box=517,193,809,289 size=700x230
2026-12-01 18:31:10 UTC  CROP  P04 P04_c02.jpg scan_box=631,289,917,397 size=700x264
2026-12-01 18:31:11 UTC  CROP  P07 P07_c01.jpg scan_box=1298,401,1641,466 size=700x133
2026-12-01 18:31:12 UTC  CROP  P08 P08_c01.jpg scan_box=226,442,692,521 size=700x119
2026-12-01 18:31:12 UTC  CROP  P11 P11_c01.jpg scan_box=1237,442,1646,512 size=700x120
2026-12-01 18:31:13 UTC  CROP  P13 P13_c01.jpg scan_box=321,637,448,691 size=700x298
2026-12-01 18:31:13 UTC  CROP  P13 P13_c02.jpg scan_box=953,617,1303,694 size=700x154
2026-12-01 18:31:14 UTC  CROP  P13 P13_c03.jpg scan_box=1334,548,1466,610 size=700x329
2026-12-01 18:31:14 UTC  CROP  P14 P14_c01.jpg scan_box=313,840,657,896 size=700x114
2026-12-01 18:31:14 UTC  CROP  P14 P14_c02.jpg scan_box=565,755,766,819 size=700x223
2026-12-01 18:31:14 UTC  CROP  P15 P15_c01.jpg scan_box=311,1022,648,1109 size=700x181
2026-12-01 18:31:15 UTC  CROP  P16 P16_c01.jpg scan_box=684,1204,870,1263 size=700x222
2026-12-01 18:31:15 UTC  CROP  P16 P16_c02.jpg scan_box=292,1315,515,1391 size=700x239
2026-12-01 18:31:16 UTC  CROP  P17 P17_c01.jpg scan_box=264,1579,795,1654 size=700x99
2026-12-01 18:31:16 UTC  CROP  P17 P17_c02.jpg scan_box=402,1640,771,1745 size=700x199
2026-12-01 18:31:17 UTC  CROP  P17 P17_c03.jpg scan_box=569,1517,802,1580 size=700x189
2026-12-01 18:31:18 UTC  CROP  P18 P18_c01.jpg scan_box=535,1859,720,1925 size=700x250
2026-12-01 18:31:18 UTC  CROP  P18 P18_c02.jpg scan_box=263,1940,471,2021 size=700x273
2026-12-01 18:31:19 UTC  CROP  P18 P18_c03.jpg scan_box=781,1870,999,1965 size=700x305
2026-12-01 18:31:20 UTC  CROP  P19 P19_c01.jpg scan_box=695,2116,991,2180 size=700x151
2026-12-01 18:31:21 UTC  CROP  P20 P20_c01.jpg scan_box=1146,2075,1329,2165 size=700x344
2026-12-01 18:31:22 UTC  CROP  P21 P21_c01.jpg scan_box=791,2077,1096,2139 size=700x142
2026-12-01 18:31:22 UTC  CROP  P23 P23_c01.jpg scan_box=920,2185,1356,2249 size=700x103
2026-12-01 18:31:23 UTC  CROP  P24 P24_c01.jpg scan_box=1319,2181,1518,2243 size=700x218
2026-12-01 18:31:23 UTC  CROP  P25 P25_c01.jpg scan_box=772,2241,918,2303 size=700x297
2026-12-01 18:31:51 UTC  CROP  P13 P13_c04.jpg scan_box=788,597,896,653 size=700x363
2026-12-01 18:31:51 UTC  CROP  P17 P17_c04.jpg scan_box=489,1684,715,1766 size=700x254
2026-12-01 18:32:56 UTC  READINGS  places=24 letters=47 seen_sha256=ab06c619b46b38332b94626a4e5a6c10aa3ae7416b4e157087af86986de42ce7
2026-12-01 18:36:11 UTC  APPLY  places=24 changed=18 page_sha256=3b0550469db0704e41144868aa54bd63bd86a4cc2fc7b4c9e9201168e7ba850c answers_sha256=f308720827c6c83d491931adec003da87092dc33aff8d049b7596afe0c5961f9 unknown_commands=0
2026-12-01 18:36:12 UTC  DONE  all conditions hold
```
