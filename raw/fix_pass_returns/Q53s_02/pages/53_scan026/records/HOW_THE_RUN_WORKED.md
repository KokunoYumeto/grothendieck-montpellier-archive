# How the run worked: Q53s_02_53_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q53s_02_53_026

Page: cote 53, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 16:39:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| mine | 19 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 5 |
| medium | 10 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| changed, without a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: P05 (none (G01 x0.96)).

## The log

```
2026-12-02 15:58:45 UTC  PLACES  places=25 pictures=7 his=0 placed_by_map=29
2026-12-02 16:01:14 UTC  CROP  P01 P01_c01.jpg scan_box=345,57,814,238 size=700x270
2026-12-02 16:01:14 UTC  CROP  P02 P02_c01.jpg scan_box=1468,229,1558,302 size=700x568
2026-12-02 16:01:14 UTC  CROP  P03 P03_c01.jpg scan_box=607,303,940,383 size=700x168
2026-12-02 16:01:15 UTC  CROP  P04 P04_c01.jpg scan_box=751,377,1073,441 size=700x139
2026-12-02 16:01:15 UTC  CROP  P06 P06_c01.jpg scan_box=1406,441,1552,509 size=700x326
2026-12-02 16:01:15 UTC  CROP  P07 P07_c01.jpg scan_box=407,506,665,564 size=700x157
2026-12-02 16:01:15 UTC  CROP  P08 P08_c01.jpg scan_box=759,560,1139,689 size=700x238
2026-12-02 16:01:15 UTC  CROP  P08 P08_c02.jpg scan_box=1109,579,1544,663 size=700x135
2026-12-02 16:01:15 UTC  CROP  P09 P09_c01.jpg scan_box=766,668,1168,772 size=700x181
2026-12-02 16:01:16 UTC  CROP  P10 P10_c01.jpg scan_box=557,784,607,850 size=530x700
2026-12-02 16:01:16 UTC  CROP  P11 P11_c01.jpg scan_box=703,792,937,853 size=700x182
2026-12-02 16:01:16 UTC  CROP  P13 P13_c01.jpg scan_box=358,915,570,996 size=700x267
2026-12-02 16:01:16 UTC  CROP  P14 P14_c01.jpg scan_box=413,994,1041,1096 size=700x114
2026-12-02 16:01:16 UTC  CROP  P14 P14_c02.jpg scan_box=1035,988,1506,1089 size=700x150
2026-12-02 16:01:16 UTC  CROP  P15 P15_c01.jpg scan_box=1382,1053,1478,1140 size=700x634
2026-12-02 16:01:17 UTC  CROP  P16 P16_c01.jpg scan_box=664,1132,940,1200 size=700x172
2026-12-02 16:01:17 UTC  CROP  P18 P18_c01.jpg scan_box=1448,1533,1562,1598 size=700x399
2026-12-02 16:01:17 UTC  CROP  P19 P19_c01.jpg scan_box=291,1661,548,1736 size=700x204
2026-12-02 16:01:17 UTC  CROP  P20 P20_c01.jpg scan_box=850,1675,976,1735 size=700x333
2026-12-02 16:01:17 UTC  CROP  P22 P22_c01.jpg scan_box=1019,1947,1185,2012 size=700x274
2026-12-02 16:01:17 UTC  CROP  P23 P23_c01.jpg scan_box=1179,1947,1254,2008 size=700x569
2026-12-02 16:01:18 UTC  CROP  P26 P26_c01.jpg scan_box=730,2076,1222,2154 size=700x111
2026-12-02 16:01:18 UTC  CROP  P27 P27_c01.jpg scan_box=1246,2079,1580,2157 size=700x163
2026-12-02 16:01:18 UTC  CROP  P28 P28_c01.jpg scan_box=541,2159,626,2204 size=700x371
2026-12-02 16:01:18 UTC  CROP  P29 P29_c01.jpg scan_box=931,2153,1008,2205 size=700x473
2026-12-02 16:01:18 UTC  CROP  P31 P31_c01.jpg scan_box=165,1879,421,2053 size=700x476 on=page.jpg
2026-12-02 16:01:18 UTC  CROP  P31 P31_c02.jpg scan_box=11,2005,480,2218 size=700x318 on=page.jpg
2026-12-02 16:01:19 UTC  CROP  X01 X01_c01.jpg scan_box=925,1190,1045,1264 size=700x432 on=G04
2026-12-02 16:01:19 UTC  CROP  X01 X01_c02.jpg scan_box=1295,1193,1422,1257 size=700x353 on=G04
2026-12-02 16:03:32 UTC  READINGS  places=25 letters=25 seen_sha256=9452137193d90b48632a040ef3154217c7a362691c12d96d9bd1769a823e32bd
2026-12-02 16:06:33 UTC  CROP  P14 P14_c03.jpg scan_box=624,1035,840,1100 size=700x211
2026-12-02 16:25:35 UTC  APPLY  places=25 changed=22 page_sha256=c414aaf87875e90fbd68ac226e1e760cfd1182f5f1fa8611eb5a6fbf654d4013 answers_sha256=767edb7189c33c60cbda68f2e3e3647c21de7da50d9ed9f0d520d79bfdfc30b5 unknown_commands=1
2026-12-02 16:25:35 UTC  DONE  all conditions hold
2026-12-02 16:37:56 UTC  APPLY  places=25 changed=22 page_sha256=99ef4061b78b5fd75d87ea8e77cc05c502f2e2da4354e4654e6527a4b0db6e10 answers_sha256=4446e79e30bc2a6ec491cc8cb282960c41c7d36f161b493253bcfc4051f49490 unknown_commands=0
2026-12-02 16:37:56 UTC  DONE  all conditions hold
2026-12-02 16:39:06 UTC  DONE  all conditions hold
```
