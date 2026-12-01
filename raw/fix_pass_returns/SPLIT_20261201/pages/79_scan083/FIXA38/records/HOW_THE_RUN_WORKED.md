# How the run worked: FIXA38_79_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA38_79_083

Page: cote 79, scan 83. Written by tools/done.py from out/progress.log, 2026-12-01 15:42:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:04:18 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=0
2026-12-01 11:07:12 UTC  CROP  P02 P02_c01.jpg scan_box=430,365,687,490 size=700x340
2026-12-01 11:07:13 UTC  CROP  P02 P02_c02.jpg scan_box=689,365,880,468 size=700x377
2026-12-01 11:07:14 UTC  CROP  P02 P02_c03.jpg scan_box=885,364,1096,489 size=700x415
2026-12-01 11:07:16 UTC  CROP  P03 P03_c01.jpg scan_box=187,506,806,683 size=700x200 on=page.jpg
2026-12-01 11:07:18 UTC  CROP  P03 P03_c02.jpg scan_box=770,463,1181,635 size=700x293 on=page.jpg
2026-12-01 11:07:20 UTC  CROP  P03 P03_c03.jpg scan_box=1364,471,1624,603 size=700x355 on=page.jpg
2026-12-01 11:07:20 UTC  CROP  P03 P03_c04.jpg scan_box=921,722,1337,854 size=700x222 on=page.jpg
2026-12-01 11:07:21 UTC  CROP  P03 P03_c05.jpg scan_box=1101,818,1672,950 size=700x162 on=page.jpg
2026-12-01 11:07:22 UTC  CROP  P04 P04_c01.jpg scan_box=964,976,1128,1090 size=700x487
2026-12-01 11:07:25 UTC  CROP  P05 P05_c01.jpg scan_box=582,1169,1109,1353 size=700x244 on=page.jpg
2026-12-01 11:07:27 UTC  CROP  P06 P06_c01.jpg scan_box=959,1515,1228,1597 size=700x213
2026-12-01 11:07:27 UTC  CROP  P08 P08_c01.jpg scan_box=1401,1779,1570,1894 size=700x476
2026-12-01 11:07:29 UTC  CROP  P11 P11_c01.jpg scan_box=863,2024,954,2110 size=700x662
2026-12-01 11:07:37 UTC  CROP  P13 P13_c01.jpg scan_box=973,2182,1060,2266 size=700x676
2026-12-01 11:07:38 UTC  CROP  P14 P14_c01.jpg scan_box=1477,2162,1605,2261 size=700x541
2026-12-01 11:07:39 UTC  CROP  P15 P15_c01.jpg scan_box=243,578,774,1050 size=700x622 on=page.jpg
2026-12-01 11:07:40 UTC  CROP  P15 P15_c02.jpg scan_box=0,910,459,1581 size=479x700 on=page.jpg
2026-12-01 11:08:25 UTC  CROP  P03 P03_c06.jpg scan_box=442,614,942,878 size=700x370 on=page.jpg
2026-12-01 11:08:26 UTC  CROP  P03 P03_c07.jpg scan_box=889,638,1524,746 size=700x119 on=page.jpg
2026-12-01 11:08:34 UTC  CROP  P03 P03_c08.jpg scan_box=610,846,1137,1026 size=700x239 on=page.jpg
2026-12-01 11:08:41 UTC  CROP  P03 P03_c09.jpg scan_box=1101,886,1457,1010 size=700x244 on=page.jpg
2026-12-01 11:08:42 UTC  CROP  P09 P09_c01.jpg scan_box=516,1964,1128,2080 size=700x133
2026-12-01 11:08:43 UTC  CROP  P10 P10_c01.jpg scan_box=338,2066,889,2210 size=700x183
2026-12-01 11:08:44 UTC  CROP  P12 P12_c01.jpg scan_box=1032,2118,1308,2219 size=700x256
2026-12-01 11:08:45 UTC  CROP  P15 P15_c03.jpg scan_box=426,558,754,902 size=667x700 on=page.jpg
2026-12-01 11:10:27 UTC  READINGS  places=15 letters=25 seen_sha256=d5e690db11496cd4784dda7a7e144584a045483e4af13460fa3a83f64dde5875
2026-12-01 15:05:35 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=9
2026-12-01 15:06:01 UTC  READINGS  places=10 letters=15 seen_sha256=c7aa7266e7378386caf17784acb9241ccfc78520874b09b0c1373f86841a27fe
2026-12-01 15:06:22 UTC  CROP  P15 P15_c04.jpg scan_box=138,1008,483,1318 size=700x629
2026-12-01 15:06:22 UTC  CROP  P15 P15_c05.jpg scan_box=234,976,563,1212 size=700x502
2026-12-01 15:06:23 UTC  CROP  P02 P02_c04.jpg scan_box=803,373,1035,470 size=700x293
2026-12-01 15:06:23 UTC  CROP  P03 P03_c10.jpg scan_box=1460,820,1676,926 size=700x344
2026-12-01 15:06:24 UTC  CROP  P03 P03_c11.jpg scan_box=949,848,1137,945 size=700x361
2026-12-01 15:07:28 UTC  APPLY  places=10 changed=2 page_sha256=7a0a4dba58f16373d2601597440d869588169cb6f03a48359c86e4afb428e1f0 answers_sha256=56047ed623b71bd115d55f03ec85b35e028bfde338b52069f5913368ecfff76b unknown_commands=0
2026-12-01 15:07:29 UTC  DONE  all conditions hold
2026-12-01 15:42:05 UTC  DONE  all conditions hold
```
