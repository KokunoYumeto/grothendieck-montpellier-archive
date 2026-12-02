# How the run worked: Q80_04_80_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_04_80_025

Page: cote 80, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 09:05:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:35:20 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=33
2026-12-02 08:36:53 UTC  CROP  P02 P02_c01.jpg scan_box=944,169,1029,236 size=700x552
2026-12-02 08:36:54 UTC  CROP  P03 P03_c01.jpg scan_box=1190,162,1515,246 size=700x181
2026-12-02 08:36:54 UTC  CROP  P06 P06_c01.jpg scan_box=1350,311,1448,413 size=673x700
2026-12-02 08:36:55 UTC  CROP  P07 P07_c01.jpg scan_box=1396,416,1550,499 size=700x377
2026-12-02 08:36:55 UTC  CROP  P09 P09_c01.jpg scan_box=844,658,1105,736 size=700x209
2026-12-02 08:36:56 UTC  CROP  P11 P11_c01.jpg scan_box=556,784,792,890 size=700x314
2026-12-02 08:36:57 UTC  CROP  P13 P13_c01.jpg scan_box=506,1000,741,1087 size=700x259
2026-12-02 08:36:57 UTC  CROP  P14 P14_c01.jpg scan_box=499,1074,888,1381 size=700x552
2026-12-02 08:36:58 UTC  CROP  P17 P17_c01.jpg scan_box=906,1343,1142,1415 size=700x214
2026-12-02 08:36:58 UTC  CROP  P17 P17_c02.jpg scan_box=1142,1305,1656,1417 size=700x153
2026-12-02 08:36:59 UTC  CROP  P18 P18_c01.jpg scan_box=1030,1407,1461,1506 size=700x161
2026-12-02 08:36:59 UTC  CROP  P21 P21_c01.jpg scan_box=1020,1603,1275,1689 size=700x236
2026-12-02 08:37:00 UTC  CROP  P22 P22_c01.jpg scan_box=1424,1609,1637,1697 size=700x289
2026-12-02 08:37:00 UTC  CROP  P23 P23_c01.jpg scan_box=666,1686,1095,1785 size=700x162
2026-12-02 08:37:01 UTC  CROP  P26 P26_c01.jpg scan_box=1326,1812,1510,1903 size=700x346
2026-12-02 08:37:01 UTC  CROP  P33 P33_c01.jpg scan_box=1339,2026,1510,2133 size=700x438
2026-12-02 08:37:02 UTC  CROP  P34 P34_c01.jpg scan_box=847,2121,972,2193 size=700x403
2026-12-02 08:37:02 UTC  CROP  P36 P36_c01.jpg scan_box=35,961,363,1101 size=700x299
2026-12-02 08:37:03 UTC  CROP  P37 P37_c01.jpg scan_box=31,789,351,926 size=700x300
2026-12-02 08:38:18 UTC  READINGS  places=18 letters=35 seen_sha256=eeee91e253fd46bad8b69c1aee72de75a4a20539ca794757f040beec9b1133e9
2026-12-02 08:39:47 UTC  CROP  P11 P11_c02.jpg scan_box=810,771,1124,870 size=700x221
2026-12-02 08:39:47 UTC  CROP  P17 P17_c03.jpg scan_box=1182,1329,1396,1387 size=700x190
2026-12-02 08:39:47 UTC  CROP  P37 P37_c02.jpg scan_box=35,961,363,1101 size=700x299
2026-12-02 08:42:05 UTC  APPLY  places=18 changed=8 page_sha256=eea415cd6ccd0cd9b984ba343bbbaf09e29d209f4dbe09d4a152db15dde1ab8b answers_sha256=22c4e04047782af3248f6750203420393df5311ef117a5385a2aea6ae8f5a974 unknown_commands=0
2026-12-02 08:42:05 UTC  DONE  all conditions hold
2026-12-02 09:03:56 UTC  APPLY  places=18 changed=8 page_sha256=eea415cd6ccd0cd9b984ba343bbbaf09e29d209f4dbe09d4a152db15dde1ab8b answers_sha256=e3e09682205c879373f7da55cbb0fbb8e823394ef2bb6a8f7231530f102153f4 unknown_commands=0
2026-12-02 09:03:56 UTC  DONE  all conditions hold
2026-12-02 09:05:48 UTC  DONE  all conditions hold
```
