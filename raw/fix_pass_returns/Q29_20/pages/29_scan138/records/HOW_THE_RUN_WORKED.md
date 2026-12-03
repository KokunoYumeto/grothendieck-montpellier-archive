# How the run worked: Q29_20_29_138

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_20_29_138

Page: cote 29, scan 138. Written by tools/done.py from out/progress.log, 2026-12-03 15:08:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:04:35 UTC  PLACES  places=14 pictures=4 his=1 placed_by_map=21
2026-12-03 15:05:25 UTC  CROP  P02 P02_c01.jpg scan_box=1182,193,1328,260 size=700x321
2026-12-03 15:05:25 UTC  CROP  P05 P05_c01.jpg scan_box=396,798,484,860 size=700x493
2026-12-03 15:05:26 UTC  CROP  P06 P06_c01.jpg scan_box=271,897,382,953 size=700x353
2026-12-03 15:05:26 UTC  CROP  P08 P08_c01.jpg scan_box=274,1084,341,1157 size=642x700
2026-12-03 15:05:26 UTC  CROP  P09 P09_c01.jpg scan_box=383,1048,680,1127 size=700x186
2026-12-03 15:05:26 UTC  CROP  P10 P10_c01.jpg scan_box=372,1090,860,1165 size=700x108
2026-12-03 15:05:26 UTC  CROP  P11 P11_c01.jpg scan_box=767,1050,1159,1143 size=700x166
2026-12-03 15:05:27 UTC  CROP  P12 P12_c01.jpg scan_box=1201,1091,1299,1157 size=700x471
2026-12-03 15:05:27 UTC  CROP  P14 P14_c01.jpg scan_box=292,1464,418,1558 size=700x522
2026-12-03 15:05:27 UTC  CROP  P16 P16_c01.jpg scan_box=653,1736,870,1809 size=700x235
2026-12-03 15:05:27 UTC  CROP  P17 P17_c01.jpg scan_box=1112,1831,1645,1898 size=700x88
2026-12-03 15:05:27 UTC  CROP  P18 P18_c01.jpg scan_box=346,1939,718,2022 size=700x156
2026-12-03 15:05:27 UTC  CROP  P21 P21_c01.jpg scan_box=1123,2011,1303,2125 size=700x443
2026-12-03 15:05:28 UTC  CROP  P21 P21_c02.jpg scan_box=1431,2033,1584,2138 size=700x480
2026-12-03 15:06:24 UTC  READINGS  places=14 letters=26 seen_sha256=6da1dc4e9e78ea7ec4d5ce66f408a833c9405e10573953163e152b827bae2c46
2026-12-03 15:07:38 UTC  CROP  X01 X01_c01.jpg scan_box=785,2029,860,2121 size=571x700 on=G04
2026-12-03 15:07:38 UTC  CROP  P21 P21_c03.jpg scan_box=1296,2021,1442,2115 size=700x451
2026-12-03 15:08:46 UTC  APPLY  places=14 changed=8 page_sha256=fdd8b4fa0b2090a389f38fd8525bd8d6a337b916cb68909aeacf6ab1a509ddae answers_sha256=675522378bedb1d4d47056e60f3bed7fb4abd92edeeb6d9ca724dcb7b42b816f unknown_commands=0
2026-12-03 15:08:46 UTC  DONE  all conditions hold
```
