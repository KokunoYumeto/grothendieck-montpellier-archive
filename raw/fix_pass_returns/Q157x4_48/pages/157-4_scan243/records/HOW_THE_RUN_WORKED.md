# How the run worked: Q157x4_48_157-4_243

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_48_157-4_243

Page: cote 157-4, scan 243. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:22 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=32
2026-12-03 15:45:48 UTC  CROP  P01 P01_c01.jpg scan_box=392,190,472,261 size=700x621
2026-12-03 15:45:48 UTC  CROP  P05 P05_c01.jpg scan_box=778,294,1067,505 size=700x511
2026-12-03 15:45:49 UTC  CROP  P08 P08_c01.jpg scan_box=1316,638,1648,758 size=700x253
2026-12-03 15:45:49 UTC  CROP  P13 P13_c01.jpg scan_box=446,839,559,969 size=608x700
2026-12-03 15:45:49 UTC  CROP  P14 P14_c01.jpg scan_box=1070,837,1652,981 size=700x173
2026-12-03 15:45:50 UTC  CROP  P21 P21_c01.jpg scan_box=459,1313,677,1492 size=700x575 on=G03
2026-12-03 15:45:50 UTC  CROP  P23 P23_c01.jpg scan_box=485,1640,908,1774 size=700x222 on=G03
2026-12-03 15:45:50 UTC  CROP  P24 P24_c01.jpg scan_box=375,1771,449,1915 size=360x700 on=G03
2026-12-03 15:45:51 UTC  CROP  P26 P26_c01.jpg scan_box=400,1961,585,2095 size=700x507
2026-12-03 15:45:51 UTC  CROP  P28 P28_c01.jpg scan_box=509,2043,1057,2209 size=700x212
2026-12-03 15:45:51 UTC  CROP  P29 P29_c01.jpg scan_box=1437,2043,1551,2110 size=700x411
2026-12-03 15:45:52 UTC  CROP  P30 P30_c01.jpg scan_box=1547,2010,1680,2111 size=700x532
2026-12-03 15:45:52 UTC  CROP  P31 P31_c01.jpg scan_box=612,2171,800,2262 size=700x339
2026-12-03 15:45:52 UTC  CROP  P33 P33_c01.jpg scan_box=18,507,421,1010 size=561x700 on=G02
2026-12-03 15:45:52 UTC  CROP  P34 P34_c01.jpg scan_box=33,1561,360,2010 size=510x700 on=G03
2026-12-03 15:45:53 UTC  CROP  P35 P35_c01.jpg scan_box=34,1748,267,2021 size=597x700
2026-12-03 15:48:51 UTC  CROP  P14 P14_c02.jpg scan_box=479,993,995,1117 size=700x168
2026-12-03 15:48:51 UTC  CROP  P35 P35_c02.jpg scan_box=288,2103,375,2185 size=700x660 on=G03
2026-12-03 15:49:49 UTC  READINGS  places=16 letters=16 seen_sha256=d0fe00b1250ad434496ff0e4d6d90f99f7c15a84046cf9389b8a6fd7df868b0e
2026-12-03 15:56:08 UTC  CROP  P30 P30_c02.jpg scan_box=881,2247,1019,2336 size=700x451
2026-12-03 16:00:31 UTC  APPLY  places=16 changed=14 page_sha256=17f2a84377f47c6abe3858de4e118d0dc5be304fbbd48f7623dd03a5bc1244f5 answers_sha256=5179026bcd6c3e108031feea29c9926729b9b10161ea21c5a329b3630ec15581 unknown_commands=0
2026-12-03 16:00:31 UTC  DONE  all conditions hold
2026-12-03 16:02:58 UTC  DONE  all conditions hold
```
