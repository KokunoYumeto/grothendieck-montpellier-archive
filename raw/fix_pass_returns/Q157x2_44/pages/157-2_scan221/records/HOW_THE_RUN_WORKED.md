# How the run worked: Q157x2_44_157-2_221

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_44_157-2_221

Page: cote 157-2, scan 221. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:16 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=27
2026-12-03 15:46:19 UTC  CROP  P01 P01_c01.jpg scan_box=191,145,381,240 size=700x350
2026-12-03 15:46:19 UTC  CROP  P02 P02_c01.jpg scan_box=1270,134,1554,217 size=700x205
2026-12-03 15:46:20 UTC  CROP  P04 P04_c01.jpg scan_box=1307,511,1614,631 size=700x274
2026-12-03 15:46:20 UTC  CROP  P07 P07_c01.jpg scan_box=989,703,1328,831 size=700x264
2026-12-03 15:46:21 UTC  CROP  P07 P07_c02.jpg scan_box=1326,698,1623,820 size=700x288
2026-12-03 15:46:21 UTC  CROP  P13 P13_c01.jpg scan_box=939,1021,1153,1121 size=700x327
2026-12-03 15:46:21 UTC  CROP  P18 P18_c01.jpg scan_box=507,1427,783,1558 size=700x332
2026-12-03 15:46:22 UTC  CROP  P19 P19_c01.jpg scan_box=476,1539,836,1663 size=700x241
2026-12-03 15:46:22 UTC  CROP  P19 P19_c02.jpg scan_box=830,1478,1178,1613 size=700x272
2026-12-03 15:46:23 UTC  CROP  P21 P21_c01.jpg scan_box=664,1773,746,1913 size=410x700
2026-12-03 15:46:23 UTC  CROP  P24 P24_c01.jpg scan_box=576,1907,1046,2067 size=700x238
2026-12-03 15:46:24 UTC  CROP  P24 P24_c02.jpg scan_box=1010,1770,1588,2009 size=700x289
2026-12-03 15:46:24 UTC  CROP  P25 P25_c01.jpg scan_box=641,2019,1139,2143 size=700x174
2026-12-03 15:46:24 UTC  CROP  P29 P29_c01.jpg scan_box=15,1391,159,1547 size=646x700 on=page.jpg
2026-12-03 15:48:12 UTC  READINGS  places=11 letters=11 seen_sha256=fd22109680b08e230528ee9b5a51b8dee9b43277dc76766f774fb1e68f2d6c5c
2026-12-03 15:49:21 UTC  CROP  X01 X01_c01.jpg scan_box=974,1746,1119,1830 size=700x406 on=G04
2026-12-03 15:49:21 UTC  CROP  X02 X02_c01.jpg scan_box=1266,1177,1579,1274 size=700x217 on=G04
2026-12-03 15:50:34 UTC  APPLY  places=11 changed=8 page_sha256=20c5938c554dfe89e637055c4416eccd350721f76cd53d941bacbd18361c41e2 answers_sha256=ea23750d6a9a4f8cb84128da81e2320a2c8b9a88bb4fbc098aff8d6a2904c9cf unknown_commands=0
2026-12-03 15:50:34 UTC  DONE  all conditions hold
2026-12-03 15:58:55 UTC  DONE  all conditions hold
```
