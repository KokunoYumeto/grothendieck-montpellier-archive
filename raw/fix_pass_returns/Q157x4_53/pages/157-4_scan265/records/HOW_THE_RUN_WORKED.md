# How the run worked: Q157x4_53_157-4_265

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_53_157-4_265

Page: cote 157-4, scan 265. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 7 |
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
2026-12-03 15:49:22 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=31
2026-12-03 15:51:27 UTC  CROP  P01 P01_c01.jpg scan_box=547,86,640,170 size=700x632
2026-12-03 15:51:28 UTC  CROP  P04 P04_c01.jpg scan_box=467,358,718,475 size=700x326
2026-12-03 15:51:28 UTC  CROP  P05 P05_c01.jpg scan_box=1104,332,1510,431 size=700x171
2026-12-03 15:51:29 UTC  CROP  P06 P06_c01.jpg scan_box=221,451,808,564 size=700x135
2026-12-03 15:51:30 UTC  CROP  P12 P12_c01.jpg scan_box=977,1215,1593,1339 size=700x141
2026-12-03 15:51:31 UTC  CROP  P14 P14_c01.jpg scan_box=222,1479,438,1567 size=700x285
2026-12-03 15:51:32 UTC  CROP  P16 P16_c01.jpg scan_box=419,1638,574,1728 size=700x406
2026-12-03 15:51:32 UTC  CROP  P18 P18_c01.jpg scan_box=320,1739,468,1847 size=700x511
2026-12-03 15:51:33 UTC  CROP  P19 P19_c01.jpg scan_box=516,1622,1204,1794 size=700x175
2026-12-03 15:51:34 UTC  CROP  P21 P21_c01.jpg scan_box=1162,1657,1300,1752 size=700x482 on=G04
2026-12-03 15:51:34 UTC  CROP  P22 P22_c01.jpg scan_box=132,1779,451,1915 size=700x298 on=G04
2026-12-03 15:51:35 UTC  CROP  P24 P24_c01.jpg scan_box=520,1821,1180,1994 size=700x183
2026-12-03 15:51:36 UTC  CROP  P25 P25_c01.jpg scan_box=640,2025,731,2128 size=618x700
2026-12-03 15:51:36 UTC  CROP  P27 P27_c01.jpg scan_box=1026,2013,1232,2128 size=700x391
2026-12-03 15:51:37 UTC  CROP  P33 P33_c01.jpg scan_box=20,1779,413,2158 size=700x675
2026-12-03 15:51:38 UTC  CROP  P33 P33_c02.jpg scan_box=14,1989,351,2315 size=700x677
2026-12-03 15:54:30 UTC  CROP  P22 P22_c02.jpg scan_box=11,1810,432,2029 size=700x364 on=M01
2026-12-03 15:54:31 UTC  CROP  P24 P24_c02.jpg scan_box=529,1876,613,1991 size=511x700
2026-12-03 15:56:01 UTC  READINGS  places=15 letters=15 seen_sha256=f6548dfb9b629a1c32862548fb7fe54a8a6d0eba077e16c8fc6eca0c40141396
2026-12-03 16:01:10 UTC  APPLY  places=15 changed=8 page_sha256=bb0a6348b2a0e1e18702884eec5a2a74d32639457aebae065c6fe070f52df822 answers_sha256=18d79fdd752008b50f73145a237dafe70b0f41fd3a36a352051a782e05207c3b unknown_commands=0
2026-12-03 16:01:10 UTC  DONE  all conditions hold
```
