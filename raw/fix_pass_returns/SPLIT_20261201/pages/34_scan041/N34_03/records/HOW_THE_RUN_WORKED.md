# How the run worked: N34_03_34_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_03_34_041

Page: cote 34, scan 41. Written by tools/done.py from out/progress.log, 2026-12-01 18:25:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 5 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:04:54 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=13
2026-12-01 18:06:03 UTC  CROP  P02 P02_c01.jpg scan_box=527,42,740,119 size=700x253
2026-12-01 18:06:04 UTC  CROP  P04 P04_c01.jpg scan_box=1368,56,1470,131 size=700x515
2026-12-01 18:06:04 UTC  CROP  P06 P06_c01.jpg scan_box=1047,108,1654,194 size=700x99
2026-12-01 18:06:04 UTC  CROP  P06 P06_c02.jpg scan_box=15,172,172,318 size=700x651
2026-12-01 18:06:04 UTC  CROP  P09 P09_c01.jpg scan_box=193,276,319,369 size=700x517
2026-12-01 18:06:04 UTC  CROP  P09 P09_c02.jpg scan_box=299,274,686,382 size=700x195
2026-12-01 18:06:05 UTC  CROP  P17 P17_c01.jpg scan_box=209,615,456,706 size=700x258 on=page.jpg
2026-12-01 18:06:05 UTC  CROP  P21 P21_c01.jpg scan_box=1084,838,1172,888 size=700x398
2026-12-01 18:06:05 UTC  CROP  P22 P22_c01.jpg scan_box=599,939,855,1017 size=700x213
2026-12-01 18:06:05 UTC  CROP  P27 P27_c01.jpg scan_box=1333,1172,1418,1240 size=700x560
2026-12-01 18:06:06 UTC  CROP  P33 P33_c01.jpg scan_box=19,1324,283,1605 size=658x700
2026-12-01 18:06:06 UTC  CROP  P33 P33_c02.jpg scan_box=21,1554,283,1826 size=674x700
2026-12-01 18:06:06 UTC  CROP  P34 P34_c01.jpg scan_box=18,1767,278,2071 size=599x700
2026-12-01 18:07:26 UTC  READINGS  places=11 letters=20 seen_sha256=3e64a5b8a071428fdad23dfee3b07a102de379063ae29a73175e84b60578015f
2026-12-01 18:09:36 UTC  APPLY  places=11 changed=9 page_sha256=27bb8186310e0ab5856a380a05cf73d542f02e25191de2da6a15f2e8b08b77ac answers_sha256=aadcd82aa88882524ad87fbb0fb741162861b825d0f03b07236ca831ca3baf2a unknown_commands=0
2026-12-01 18:09:37 UTC  DONE  all conditions hold
2026-12-01 18:25:39 UTC  DONE  all conditions hold
```
