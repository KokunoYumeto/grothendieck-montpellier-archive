# How the run worked: Q34_06_34_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_06_34_029

Page: cote 34, scan 29. Written by tools/done.py from out/progress.log, 2026-12-03 11:51:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:44:57 UTC  PLACES  places=19 pictures=8 his=0 placed_by_map=19
2026-12-03 11:46:06 UTC  CROP  P01 P01_c01.jpg scan_box=986,43,1231,125 size=700x234
2026-12-03 11:46:07 UTC  CROP  P02 P02_c01.jpg scan_box=696,230,816,313 size=700x484
2026-12-03 11:46:07 UTC  CROP  P02 P02_c02.jpg scan_box=262,259,401,330 size=700x358
2026-12-03 11:46:07 UTC  CROP  P03 P03_c01.jpg scan_box=1114,418,1393,522 size=700x261
2026-12-03 11:46:07 UTC  CROP  P04 P04_c01.jpg scan_box=373,585,701,648 size=700x134
2026-12-03 11:46:07 UTC  CROP  P05 P05_c01.jpg scan_box=1169,570,1449,650 size=700x200
2026-12-03 11:46:08 UTC  CROP  P06 P06_c01.jpg scan_box=243,644,613,723 size=700x149
2026-12-03 11:46:08 UTC  CROP  P07 P07_c01.jpg scan_box=1229,628,1476,706 size=700x221
2026-12-03 11:46:08 UTC  CROP  P08 P08_c01.jpg scan_box=285,732,536,818 size=700x240
2026-12-03 11:46:08 UTC  CROP  P09 P09_c01.jpg scan_box=452,831,522,904 size=671x700
2026-12-03 11:46:08 UTC  CROP  P10 P10_c01.jpg scan_box=550,855,890,950 size=700x196
2026-12-03 11:46:09 UTC  CROP  P12 P12_c01.jpg scan_box=589,965,831,1070 size=700x304
2026-12-03 11:46:09 UTC  CROP  P13 P13_c01.jpg scan_box=583,1173,693,1233 size=700x382
2026-12-03 11:46:09 UTC  CROP  P14 P14_c01.jpg scan_box=670,1219,1034,1348 size=700x248
2026-12-03 11:46:09 UTC  CROP  P15 P15_c01.jpg scan_box=1018,1505,1384,1612 size=700x205
2026-12-03 11:46:09 UTC  CROP  P15 P15_c02.jpg scan_box=472,1546,667,1626 size=700x287
2026-12-03 11:46:10 UTC  CROP  P16 P16_c01.jpg scan_box=945,1626,1554,1748 size=700x140
2026-12-03 11:46:10 UTC  CROP  P17 P17_c01.jpg scan_box=724,1751,1148,1842 size=700x150
2026-12-03 11:46:10 UTC  CROP  P18 P18_c01.jpg scan_box=314,1918,832,2020 size=700x138
2026-12-03 11:46:10 UTC  CROP  P20 P20_c01.jpg scan_box=1177,793,1648,1058 size=700x394 on=G03
2026-12-03 11:46:10 UTC  CROP  P21 P21_c01.jpg scan_box=34,767,258,1558 size=198x700 on=page.jpg
2026-12-03 11:47:01 UTC  CROP  P20 P20_c02.jpg scan_box=1121,694,1638,852 size=700x214 on=G03
2026-12-03 11:47:01 UTC  CROP  P21 P21_c02.jpg scan_box=83,1010,270,1554 size=241x700 on=page.jpg
2026-12-03 11:47:59 UTC  READINGS  places=19 letters=38 seen_sha256=302ce5abb88befc9500f2dc3f2452fd443574573a3de98c9f16f8562fa431ffd
2026-12-03 11:48:58 UTC  CROP  P13 P13_c02.jpg scan_box=279,1111,404,1173 size=700x347 on=G05
2026-12-03 11:48:58 UTC  CROP  P18 P18_c02.jpg scan_box=1429,1824,1528,1897 size=700x516
2026-12-03 11:51:29 UTC  APPLY  places=19 changed=4 page_sha256=6891d5d3739251c92fa01ec4b5ed14bf33577d67a632cb2be01751e5d20062a5 answers_sha256=34bc39961a77420405b7fa0307fbabfa71e39bc522c2a00ac1f41ac16d253fa8 unknown_commands=0
2026-12-03 11:51:29 UTC  DONE  all conditions hold
```
