# How the run worked: Q157x2_16_157-2_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_16_157-2_079

Page: cote 157-2, scan 79. Written by tools/done.py from out/progress.log, 2026-12-03 16:08:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:36 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=26
2026-12-03 15:42:16 UTC  CROP  P03 P03_c01.jpg scan_box=1240,239,1368,321 size=700x448
2026-12-03 15:42:16 UTC  CROP  P04 P04_c01.jpg scan_box=1515,232,1671,328 size=700x431
2026-12-03 15:42:16 UTC  CROP  P06 P06_c01.jpg scan_box=1187,500,1289,577 size=700x528
2026-12-03 15:42:17 UTC  CROP  P07 P07_c01.jpg scan_box=1549,499,1677,577 size=700x427
2026-12-03 15:42:17 UTC  CROP  P09 P09_c01.jpg scan_box=630,596,700,704 size=454x700
2026-12-03 15:42:17 UTC  CROP  P14 P14_c01.jpg scan_box=1403,990,1501,1074 size=700x600
2026-12-03 15:42:17 UTC  CROP  P15 P15_c01.jpg scan_box=443,1106,656,1202 size=700x315
2026-12-03 15:42:18 UTC  CROP  P18 P18_c01.jpg scan_box=487,1570,874,1677 size=700x194
2026-12-03 15:42:18 UTC  CROP  P25 P25_c01.jpg scan_box=302,2014,909,2150 size=700x157
2026-12-03 15:42:18 UTC  CROP  P29 P29_c01.jpg scan_box=35,888,695,1244 size=700x378 on=page.jpg
2026-12-03 15:42:18 UTC  CROP  P29 P29_c02.jpg scan_box=23,1144,499,1591 size=700x657 on=page.jpg
2026-12-03 15:42:19 UTC  CROP  X01 X01_c01.jpg scan_box=656,2070,924,2177 size=700x279 on=G04
2026-12-03 15:44:29 UTC  READINGS  places=10 letters=10 seen_sha256=04ca13ec8a77bd6ba9db62d6a0ad43f0627373e3d3dbffc26e8d9b21164eb632
2026-12-03 15:46:42 UTC  CROP  P24 P24_c01.jpg scan_box=831,1895,1051,2020 size=700x398
2026-12-03 15:48:07 UTC  APPLY  places=10 changed=10 page_sha256=ca5875bb87c56ceb0eb47b7558bd5f6b4d0cbe51be602c2b77a8b519a42b770d answers_sha256=7f4afc1fb65703f369ac0d7fa71feffe4e55b9f64ace3e78e816722320b45d7a unknown_commands=0
2026-12-03 15:48:07 UTC  DONE  all conditions hold
2026-12-03 16:08:06 UTC  DONE  all conditions hold
```
