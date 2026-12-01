# How the run worked: FIXA86_77_124

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA86_77_124

Page: cote 77, scan 124. Written by tools/done.py from out/progress.log, 2026-12-01 11:25:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:44:01 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=0
2026-12-01 10:44:28 UTC  CROP  P01 P01_c01.jpg scan_box=1422,22,1589,99 size=700x323
2026-12-01 10:44:28 UTC  CROP  P03 P03_c01.jpg scan_box=937,133,1100,216 size=700x356
2026-12-01 10:44:28 UTC  CROP  P04 P04_c01.jpg scan_box=1202,126,1481,212 size=700x216
2026-12-01 10:44:29 UTC  CROP  P07 P07_c01.jpg scan_box=737,418,836,498 size=700x566
2026-12-01 10:44:29 UTC  CROP  P08 P08_c01.jpg scan_box=965,431,1112,519 size=700x419
2026-12-01 10:44:30 UTC  CROP  P11 P11_c01.jpg scan_box=221,827,306,909 size=700x675 on=G04
2026-12-01 10:44:30 UTC  CROP  P12 P12_c01.jpg scan_box=217,1103,433,1165 size=700x201
2026-12-01 10:44:30 UTC  CROP  P13 P13_c01.jpg scan_box=221,1213,327,1306 size=700x614
2026-12-01 10:44:31 UTC  CROP  P14 P14_c01.jpg scan_box=542,1211,783,1318 size=700x311
2026-12-01 10:44:31 UTC  CROP  P15 P15_c01.jpg scan_box=628,1325,836,1408 size=700x279
2026-12-01 10:44:32 UTC  CROP  P16 P16_c01.jpg scan_box=1168,1303,1528,1406 size=700x200
2026-12-01 10:44:32 UTC  CROP  P17 P17_c01.jpg scan_box=662,1508,890,1607 size=700x304
2026-12-01 10:44:32 UTC  CROP  P18 P18_c01.jpg scan_box=360,1610,490,1676 size=700x355
2026-12-01 10:44:53 UTC  CROP  P19 P19_c01.jpg scan_box=501,1609,829,1679 size=700x149
2026-12-01 10:44:53 UTC  CROP  P20 P20_c01.jpg scan_box=410,1656,792,1773 size=700x214
2026-12-01 10:44:54 UTC  CROP  P21 P21_c01.jpg scan_box=481,1723,583,1785 size=700x425
2026-12-01 10:44:54 UTC  CROP  P22 P22_c01.jpg scan_box=244,1824,364,1895 size=700x414
2026-12-01 10:44:55 UTC  CROP  P23 P23_c01.jpg scan_box=659,1797,761,1874 size=700x528
2026-12-01 10:44:55 UTC  CROP  P24 P24_c01.jpg scan_box=1145,1879,1377,1968 size=700x269
2026-12-01 10:44:55 UTC  CROP  P25 P25_c01.jpg scan_box=1154,1963,1264,2040 size=700x490
2026-12-01 10:44:56 UTC  CROP  P26 P26_c01.jpg scan_box=785,2210,1320,2314 size=700x136 on=page.jpg
2026-12-01 10:44:56 UTC  CROP  P26 P26_c02.jpg scan_box=1264,2198,1583,2322 size=700x272 on=page.jpg
2026-12-01 10:44:57 UTC  CROP  P27 P27_c01.jpg scan_box=19,1631,267,2230 size=290x700 on=page.jpg
2026-12-01 10:44:57 UTC  CROP  P27 P27_c02.jpg scan_box=19,1085,267,1672 size=296x700 on=page.jpg
2026-12-01 10:45:12 UTC  CROP  P15 P15_c02.jpg scan_box=469,1334,937,1411 size=700x115
2026-12-01 10:45:12 UTC  CROP  P15 P15_c03.jpg scan_box=119,1843,251,2015 size=537x700 on=page.jpg
2026-12-01 10:45:13 UTC  CROP  P27 P27_c03.jpg scan_box=147,1204,223,1325 size=440x700 on=page.jpg
2026-12-01 10:45:13 UTC  CROP  P26 P26_c03.jpg scan_box=937,2206,1272,2322 size=700x242 on=page.jpg
2026-12-01 10:46:03 UTC  READINGS  places=27 letters=49 seen_sha256=549b10e1ac96bbae32771ecbcf0dcbc5822bbb3a94aef3a063a10494b6b1e2ba
2026-12-01 10:46:13 UTC  CROP  P18 P18_c02.jpg scan_box=366,1609,504,1679 size=700x355
2026-12-01 10:46:13 UTC  CROP  P20 P20_c02.jpg scan_box=410,1662,589,1723 size=700x239
2026-12-01 10:46:14 UTC  CROP  P04 P04_c02.jpg scan_box=1290,123,1474,207 size=700x320
2026-12-01 10:46:14 UTC  CROP  P05 P05_c01.jpg scan_box=855,317,1014,402 size=700x374
2026-12-01 10:46:14 UTC  CROP  P09 P09_c01.jpg scan_box=616,514,773,607 size=700x415
2026-12-01 10:46:15 UTC  CROP  P10 P10_c01.jpg scan_box=996,583,1153,675 size=700x410
2026-12-01 10:46:15 UTC  CROP  P13 P13_c02.jpg scan_box=232,1217,462,1296 size=700x240
2026-12-01 10:47:24 UTC  APPLY  places=27 changed=9 page_sha256=a47c8a47eca33dff8cd9ad793a1e2cd90ed6b4b58ab92e8e101e2a2857f01ae2 answers_sha256=c07b4f2158f100a23f2dd6a9c546564112a56e7c0088636ca708a3e37a2a7a47 unknown_commands=0
2026-12-01 10:47:52 UTC  APPLY  places=27 changed=10 page_sha256=3bd2973d2b43e4129f5dc542a18e12619ca7e0fb6afb0897776a94e268f5bf92 answers_sha256=c635ab0e21649c52d6246058bfa54376b827fad0ec7aab7044af809c7aa0e48b unknown_commands=0
2026-12-01 10:47:52 UTC  DONE  all conditions hold
2026-12-01 11:25:16 UTC  DONE  all conditions hold
```
