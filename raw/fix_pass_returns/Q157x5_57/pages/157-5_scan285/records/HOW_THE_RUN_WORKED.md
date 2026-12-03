# How the run worked: Q157x5_57_157-5_285

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_57_157-5_285

Page: cote 157-5, scan 285. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:29 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=24
2026-12-03 15:31:14 UTC  CROP  P02 P02_c01.jpg scan_box=1288,140,1384,223 size=700x605
2026-12-03 15:31:14 UTC  CROP  P03 P03_c01.jpg scan_box=1382,148,1452,221 size=671x700
2026-12-03 15:31:14 UTC  CROP  P08 P08_c01.jpg scan_box=1428,277,1569,361 size=700x417
2026-12-03 15:31:14 UTC  CROP  P11 P11_c01.jpg scan_box=353,446,644,576 size=700x313
2026-12-03 15:31:14 UTC  CROP  P14 P14_c01.jpg scan_box=220,730,633,868 size=700x234 on=G01
2026-12-03 15:31:15 UTC  CROP  P15 P15_c01.jpg scan_box=211,872,353,971 size=700x488
2026-12-03 15:31:15 UTC  CROP  P18 P18_c01.jpg scan_box=1082,1169,1242,1290 size=700x529
2026-12-03 15:31:15 UTC  CROP  P19 P19_c01.jpg scan_box=1115,1314,1266,1390 size=700x352
2026-12-03 15:31:15 UTC  CROP  P20 P20_c01.jpg scan_box=348,1543,484,1646 size=700x530
2026-12-03 15:31:16 UTC  CROP  P22 P22_c01.jpg scan_box=1303,1813,1559,1957 size=700x394
2026-12-03 15:31:16 UTC  CROP  P23 P23_c01.jpg scan_box=645,1996,970,2167 size=700x368
2026-12-03 15:31:16 UTC  CROP  P23 P23_c02.jpg scan_box=1048,1942,1483,2177 size=700x378
2026-12-03 15:31:16 UTC  CROP  P24 P24_c01.jpg scan_box=1005,2162,1545,2255 size=700x121
2026-12-03 15:31:51 UTC  CROP  P25 P25_c01.jpg scan_box=19,1266,443,1910 size=461x700 on=page.jpg
2026-12-03 15:31:51 UTC  CROP  P25 P25_c02.jpg scan_box=11,735,651,1314 size=700x633 on=page.jpg
2026-12-03 15:31:51 UTC  CROP  P25 P25_c03.jpg scan_box=27,367,711,823 size=700x467 on=page.jpg
2026-12-03 15:35:26 UTC  READINGS  places=13 letters=13 seen_sha256=6d133b82f65fc01bd4d20784e6429f2bfc89c6e942f54cc60a9dd0d58727dea4
2026-12-03 15:38:59 UTC  APPLY  places=13 changed=9 page_sha256=8b6602775048a4df8f99b401698f832538bbbf1bdbdfd39ca4c39d1355e1644c answers_sha256=0d432d65260fa7bb424f5194a8a887af4f409300da01d73278bcceae34bb929c unknown_commands=0
2026-12-03 15:38:59 UTC  DONE  all conditions hold
2026-12-03 16:01:06 UTC  CROP  X01 X01_c01.jpg scan_box=1195,270,1272,317 size=700x427 on=G01
2026-12-03 16:01:07 UTC  CROP  X02 X02_c01.jpg scan_box=351,1820,469,1888 size=700x403 on=G05
2026-12-03 16:01:39 UTC  APPLY  places=13 changed=11 page_sha256=a524e2a9f7bc38ed34fc523b3b595723aad20aa5c14e03deced7ba96e10e42b4 answers_sha256=0d432d65260fa7bb424f5194a8a887af4f409300da01d73278bcceae34bb929c unknown_commands=0
2026-12-03 16:01:39 UTC  DONE  all conditions hold
2026-12-03 16:02:18 UTC  DONE  all conditions hold
```
