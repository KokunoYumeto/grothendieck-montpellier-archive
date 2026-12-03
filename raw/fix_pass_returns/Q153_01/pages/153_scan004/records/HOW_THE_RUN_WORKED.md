# How the run worked: Q153_01_153_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q153_01_153_004

Page: cote 153, scan 4. Written by tools/done.py from out/progress.log, 2026-12-03 12:01:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:55:49 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=16
2026-12-03 11:56:18 UTC  CROP  P03 P03_c01.jpg scan_box=267,270,626,386 size=700x226
2026-12-03 11:56:19 UTC  CROP  P03 P03_c02.jpg scan_box=628,387,1225,487 size=700x117
2026-12-03 11:56:19 UTC  CROP  P04 P04_c01.jpg scan_box=893,475,1223,586 size=700x235
2026-12-03 11:56:19 UTC  CROP  P08 P08_c01.jpg scan_box=549,808,1140,912 size=700x123
2026-12-03 11:56:19 UTC  CROP  P09 P09_c01.jpg scan_box=579,1177,1234,1301 size=700x133
2026-12-03 11:56:19 UTC  CROP  P10 P10_c01.jpg scan_box=582,1302,1227,1429 size=700x138
2026-12-03 11:56:19 UTC  CROP  P11 P11_c01.jpg scan_box=665,1589,1048,1705 size=700x212
2026-12-03 11:56:19 UTC  CROP  P11 P11_c02.jpg scan_box=1053,1602,1511,1725 size=700x188
2026-12-03 11:56:20 UTC  CROP  P12 P12_c01.jpg scan_box=899,1733,1141,1875 size=700x411 on=G05
2026-12-03 11:56:20 UTC  CROP  P13 P13_c01.jpg scan_box=897,1981,1114,2110 size=700x416
2026-12-03 11:56:20 UTC  CROP  P15 P15_c01.jpg scan_box=908,2364,1130,2464 size=700x315 on=G06
2026-12-03 11:56:20 UTC  CROP  P16 P16_c01.jpg scan_box=1225,2463,1825,2569 size=700x124
2026-12-03 11:56:20 UTC  CROP  P19 P19_c01.jpg scan_box=1452,702,2184,865 size=700x156 on=G03
2026-12-03 11:56:20 UTC  CROP  P19 P19_c02.jpg scan_box=1427,853,2176,984 size=700x122 on=G03
2026-12-03 11:56:21 UTC  CROP  P19 P19_c03.jpg scan_box=1436,971,2152,1159 size=700x184 on=G03
2026-12-03 11:56:21 UTC  CROP  P20 P20_c01.jpg scan_box=1380,1182,2163,1332 size=700x134 on=G04
2026-12-03 11:56:21 UTC  CROP  P20 P20_c02.jpg scan_box=1382,1342,2151,1537 size=700x178 on=G04
2026-12-03 11:57:25 UTC  CROP  P16 P16_c02.jpg scan_box=1623,2411,1966,2603 size=700x392 on=page.jpg
2026-12-03 11:57:25 UTC  CROP  P20 P20_c03.jpg scan_box=1358,1338,1558,1429 size=700x318 on=G04
2026-12-03 11:57:56 UTC  READINGS  places=12 letters=24 seen_sha256=c7cb9a61b1cf8234f89fa6c4eba3d933436a6d0163d905720986ff6d5bc43464
2026-12-03 11:59:58 UTC  CROP  X01 X01_c01.jpg scan_box=1791,360,1876,431 size=700x585 on=G01
2026-12-03 12:01:12 UTC  APPLY  places=12 changed=5 page_sha256=d6d580382cd18e7c1cb179272be02a5619d64898882d3592f2a4cb769355056f answers_sha256=e71371e540d566ea6ebbdb4d1a84bb8dff928bc6d1a91625255224a980088445 unknown_commands=0
2026-12-03 12:01:12 UTC  DONE  all conditions hold
```
