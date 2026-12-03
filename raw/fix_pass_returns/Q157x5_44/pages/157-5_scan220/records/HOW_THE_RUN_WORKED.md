# How the run worked: Q157x5_44_157-5_220

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_44_157-5_220

Page: cote 157-5, scan 220. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:14:34 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=34
2026-12-03 15:15:33 UTC  CROP  P01 P01_c01.jpg scan_box=991,65,1177,165 size=700x376
2026-12-03 15:15:33 UTC  CROP  P02 P02_c01.jpg scan_box=1481,65,1618,154 size=700x455
2026-12-03 15:15:33 UTC  CROP  P03 P03_c01.jpg scan_box=223,263,346,351 size=700x501
2026-12-03 15:15:33 UTC  CROP  P05 P05_c01.jpg scan_box=675,215,906,320 size=700x318
2026-12-03 15:15:34 UTC  CROP  P06 P06_c01.jpg scan_box=1050,219,1253,321 size=700x352
2026-12-03 15:15:34 UTC  CROP  P10 P10_c01.jpg scan_box=217,602,786,747 size=700x178
2026-12-03 15:15:34 UTC  CROP  P14 P14_c01.jpg scan_box=241,1165,514,1275 size=700x282
2026-12-03 15:15:34 UTC  CROP  P16 P16_c01.jpg scan_box=1181,1088,1271,1198 size=573x700
2026-12-03 15:15:34 UTC  CROP  P17 P17_c01.jpg scan_box=601,1327,947,1477 size=700x303 on=G03
2026-12-03 15:15:35 UTC  CROP  P21 P21_c01.jpg scan_box=431,1680,684,1808 size=700x354 on=G03
2026-12-03 15:15:35 UTC  CROP  P25 P25_c01.jpg scan_box=1231,1896,1332,1972 size=700x527
2026-12-03 15:15:35 UTC  CROP  P30 P30_c01.jpg scan_box=1265,1923,1502,2043 size=700x354
2026-12-03 15:15:35 UTC  CROP  P31 P31_c01.jpg scan_box=1505,1930,1644,2034 size=700x524
2026-12-03 15:15:35 UTC  CROP  P33 P33_c01.jpg scan_box=533,2215,634,2301 size=700x596
2026-12-03 15:17:11 UTC  READINGS  places=14 letters=14 seen_sha256=ac76bc716f0da4921e083730cbb30c23f81bd5eafff52c3bc1f1a6d53fc63038
2026-12-03 15:18:19 UTC  CROP  X01 X01_c01.jpg scan_box=144,2031,582,2178 size=700x235 on=G03
2026-12-03 15:18:19 UTC  CROP  X02 X02_c01.jpg scan_box=937,952,1246,1065 size=700x256 on=G02
2026-12-03 15:21:06 UTC  APPLY  places=14 changed=14 page_sha256=d158961ebc691fe27b457f6d36b68d68805ff8f212923c587b2fff3b81eef36d answers_sha256=5e332f17f89132ccb85a29fcedc6f227dc83d78458191512429e34ae52b76a82 unknown_commands=0
2026-12-03 15:21:07 UTC  DONE  all conditions hold
2026-12-03 15:32:46 UTC  APPLY  places=14 changed=14 page_sha256=77f03bcf89bf5d96b12f80db2774f0132fb580bb172e2993cff7ab3c74952c2e answers_sha256=1d2da65badfdb5308b0b51ce414629d4e2ff60f53358ba1057eb0bfb50cb5797 unknown_commands=0
2026-12-03 15:32:47 UTC  DONE  all conditions hold
2026-12-03 15:53:37 UTC  APPLY  places=14 changed=15 page_sha256=bf7e5e3f32efd1a8d0d516e6c717a1130bfafc7c9aaf44fae60a24b46cd9309a answers_sha256=1d2da65badfdb5308b0b51ce414629d4e2ff60f53358ba1057eb0bfb50cb5797 unknown_commands=0
2026-12-03 15:53:37 UTC  DONE  all conditions hold
2026-12-03 15:59:33 UTC  DONE  all conditions hold
```
