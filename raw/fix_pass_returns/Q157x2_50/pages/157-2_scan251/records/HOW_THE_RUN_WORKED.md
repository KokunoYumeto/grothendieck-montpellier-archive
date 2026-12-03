# How the run worked: Q157x2_50_157-2_251

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_50_157-2_251

Page: cote 157-2, scan 251. Written by tools/done.py from out/progress.log, 2026-12-03 15:52:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:47:30 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=25
2026-12-03 15:49:04 UTC  CROP  P02 P02_c01.jpg scan_box=693,101,1089,184 size=700x147
2026-12-03 15:49:05 UTC  CROP  P02 P02_c02.jpg scan_box=1170,73,1309,131 size=700x292
2026-12-03 15:49:05 UTC  CROP  P03 P03_c01.jpg scan_box=244,189,521,255 size=700x167
2026-12-03 15:49:05 UTC  CROP  P04 P04_c01.jpg scan_box=817,173,931,224 size=700x313
2026-12-03 15:49:05 UTC  CROP  P06 P06_c01.jpg scan_box=943,222,1123,299 size=700x299
2026-12-03 15:49:06 UTC  CROP  P08 P08_c01.jpg scan_box=717,312,900,384 size=700x275
2026-12-03 15:49:06 UTC  CROP  P09 P09_c01.jpg scan_box=547,541,864,614 size=700x161
2026-12-03 15:49:06 UTC  CROP  P10 P10_c01.jpg scan_box=443,634,543,724 size=700x630
2026-12-03 15:49:07 UTC  CROP  P10 P10_c02.jpg scan_box=1211,569,1356,679 size=700x531
2026-12-03 15:49:07 UTC  CROP  P12 P12_c01.jpg scan_box=1102,678,1229,763 size=700x469
2026-12-03 15:49:07 UTC  CROP  P18 P18_c01.jpg scan_box=1467,1523,1667,1603 size=700x280
2026-12-03 15:49:07 UTC  CROP  P22 P22_c01.jpg scan_box=553,1894,725,2001 size=700x435
2026-12-03 15:49:08 UTC  CROP  P23 P23_c01.jpg scan_box=685,1959,859,2028 size=700x278
2026-12-03 15:49:08 UTC  CROP  P24 P24_c01.jpg scan_box=629,2044,737,2115 size=700x460
2026-12-03 15:49:08 UTC  CROP  P25 P25_c01.jpg scan_box=592,2170,719,2273 size=700x568
2026-12-03 15:49:09 UTC  CROP  P25 P25_c02.jpg scan_box=1110,2157,1254,2238 size=700x394
2026-12-03 15:49:09 UTC  CROP  P25 P25_c03.jpg scan_box=782,2089,958,2165 size=700x302
2026-12-03 15:50:39 UTC  READINGS  places=13 letters=13 seen_sha256=166cc30aca74153388d2dfd92f3636da3bb6916b111e3317f72595f8e1dbbf18
2026-12-03 15:52:39 UTC  APPLY  places=13 changed=10 page_sha256=f03a53e85f589191f1aa4edff9106e1a9de0da19e0abe4c340afc40d1de9f7e8 answers_sha256=7bf8abcd0adb9c863aa8f2792f0097148c7a548351de8fb67cddefe18d8ad835 unknown_commands=0
2026-12-03 15:52:39 UTC  DONE  all conditions hold
```
