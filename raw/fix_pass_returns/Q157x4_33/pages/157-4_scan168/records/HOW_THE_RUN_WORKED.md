# How the run worked: Q157x4_33_157-4_168

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_33_157-4_168

Page: cote 157-4, scan 168. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:26 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=29
2026-12-03 15:48:00 UTC  CROP  P01 P01_c01.jpg scan_box=198,100,529,201 size=700x214
2026-12-03 15:48:01 UTC  CROP  P02 P02_c01.jpg scan_box=865,72,942,153 size=665x700
2026-12-03 15:48:01 UTC  CROP  P03 P03_c01.jpg scan_box=1265,65,1402,146 size=700x414
2026-12-03 15:48:01 UTC  CROP  P05 P05_c01.jpg scan_box=1141,154,1413,247 size=700x239
2026-12-03 15:48:01 UTC  CROP  P07 P07_c01.jpg scan_box=225,432,440,526 size=700x306
2026-12-03 15:48:02 UTC  CROP  P08 P08_c01.jpg scan_box=996,451,1422,538 size=700x143
2026-12-03 15:48:02 UTC  CROP  P11 P11_c01.jpg scan_box=47,464,193,892 size=239x700
2026-12-03 15:48:02 UTC  CROP  P11 P11_c02.jpg scan_box=46,16,180,463 size=210x700
2026-12-03 15:48:02 UTC  CROP  P12 P12_c01.jpg scan_box=620,641,1114,726 size=700x120
2026-12-03 15:48:03 UTC  CROP  P13 P13_c01.jpg scan_box=344,803,793,901 size=700x153
2026-12-03 15:48:03 UTC  CROP  P13 P13_c02.jpg scan_box=255,997,988,1099 size=700x97
2026-12-03 15:48:03 UTC  CROP  P14 P14_c01.jpg scan_box=204,1073,933,1162 size=700x85
2026-12-03 15:48:03 UTC  CROP  P15 P15_c01.jpg scan_box=630,1184,806,1281 size=700x386
2026-12-03 15:48:03 UTC  CROP  P17 P17_c01.jpg scan_box=831,1197,1586,1319 size=700x113
2026-12-03 15:48:04 UTC  CROP  P21 P21_c01.jpg scan_box=583,1665,720,1772 size=700x547
2026-12-03 15:48:04 UTC  CROP  P22 P22_c01.jpg scan_box=1385,1684,1583,1782 size=700x346
2026-12-03 15:48:04 UTC  CROP  P30 P30_c01.jpg scan_box=30,1202,366,1649 size=526x700 on=G03
2026-12-03 15:48:04 UTC  CROP  P30 P30_c02.jpg scan_box=15,1575,294,1969 size=496x700 on=G03
2026-12-03 15:48:05 UTC  CROP  P31 P31_c01.jpg scan_box=1001,797,1670,953 size=700x163 on=G02
2026-12-03 15:51:16 UTC  READINGS  places=16 letters=16 seen_sha256=a4851e60bc7b8ed347eecadfffa29f504acc5d9cb0ce0418e7bbe5b0fbbd986f
2026-12-03 15:56:32 UTC  CROP  X01 X01_c01.jpg scan_box=349,1106,1009,1320 size=700x227 on=G03
2026-12-03 15:56:32 UTC  CROP  P10 P10_c01.jpg scan_box=647,571,971,650 size=700x171
2026-12-03 16:02:13 UTC  APPLY  places=16 changed=13 page_sha256=3c0af4846a8582c5dc9ac51609fd9b9606d98f4c5827c91f9f5d7393df66e2c5 answers_sha256=bcf4698077918408bd0f90c912a13542e19c1e613804661f39edee03af261029 unknown_commands=0
2026-12-03 16:02:13 UTC  DONE  all conditions hold
2026-12-03 16:03:01 UTC  DONE  all conditions hold
```
