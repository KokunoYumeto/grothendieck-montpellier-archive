# How the run worked: FIXA75_77_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA75_77_003

Page: cote 77, scan 3. Written by tools/done.py from out/progress.log, 2026-12-01 15:48:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 5 |
| SKELETON | 5 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 22 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:58:52 UTC  PLACES  places=32 pictures=9 his=0 placed_by_map=0
2026-12-01 11:00:01 UTC  CROP  P01 P01_c01.jpg scan_box=230,239,326,298 size=700x430 on=G02
2026-12-01 11:00:03 UTC  CROP  P02 P02_c01.jpg scan_box=234,318,339,369 size=700x340
2026-12-01 11:00:05 UTC  CROP  P03 P03_c01.jpg scan_box=720,492,1003,588 size=700x237 on=G03
2026-12-01 11:00:10 UTC  CROP  P03 P03_c02.jpg scan_box=1000,500,1408,597 size=700x166 on=G03
2026-12-01 11:00:12 UTC  CROP  P04 P04_c01.jpg scan_box=237,583,376,662 size=700x398
2026-12-01 11:00:16 UTC  CROP  P05 P05_c01.jpg scan_box=712,578,1043,676 size=700x207
2026-12-01 11:00:21 UTC  CROP  P06 P06_c01.jpg scan_box=1061,567,1249,674 size=700x398
2026-12-01 11:00:27 UTC  CROP  P08 P08_c01.jpg scan_box=1203,593,1662,694 size=700x154 on=page.jpg
2026-12-01 11:00:30 UTC  CROP  P09 P09_c01.jpg scan_box=474,700,614,772 size=700x360
2026-12-01 11:00:34 UTC  CROP  P10 P10_c01.jpg scan_box=707,660,844,785 size=700x639
2026-12-01 11:00:39 UTC  CROP  P13 P13_c01.jpg scan_box=215,821,383,905 size=700x350 on=page.jpg
2026-12-01 11:00:42 UTC  CROP  P15 P15_c01.jpg scan_box=226,1106,392,1185 size=700x333 on=G05
2026-12-01 11:00:46 UTC  CROP  P18 P18_c01.jpg scan_box=260,1534,406,1617 size=700x398
2026-12-01 11:00:51 UTC  CROP  P19 P19_c01.jpg scan_box=1086,1743,1286,1812 size=700x242
2026-12-01 11:00:55 UTC  CROP  P21 P21_c01.jpg scan_box=279,1931,425,2026 size=700x455 on=G08
2026-12-01 11:00:58 UTC  CROP  P24 P24_c01.jpg scan_box=1153,1861,1274,1909 size=700x278
2026-12-01 11:01:01 UTC  CROP  P29 P29_c01.jpg scan_box=287,2251,447,2321 size=700x306
2026-12-01 11:01:06 UTC  CROP  P30 P30_c01.jpg scan_box=1267,0,1662,227 size=700x402 on=page.jpg
2026-12-01 11:01:15 UTC  CROP  P31 P31_c01.jpg scan_box=19,1706,171,2352 size=165x700 on=page.jpg
2026-12-01 11:01:26 UTC  CROP  P31 P31_c02.jpg scan_box=19,1180,179,1742 size=199x700 on=page.jpg
2026-12-01 11:01:37 UTC  CROP  P32 P32_c01.jpg scan_box=119,1833,275,2356 size=209x700 on=page.jpg
2026-12-01 11:01:50 UTC  CROP  P32 P32_c02.jpg scan_box=119,1251,271,1862 size=174x700 on=page.jpg
2026-12-01 11:01:57 UTC  CROP  P20 P20_c01.jpg scan_box=558,1817,660,1879 size=700x425
2026-12-01 11:01:57 UTC  CROP  P26 P26_c01.jpg scan_box=596,2002,778,2101 size=700x381
2026-12-01 11:01:57 UTC  CROP  P28 P28_c01.jpg scan_box=1374,2056,1524,2154 size=700x457
2026-12-01 11:01:58 UTC  CROP  P14 P14_c01.jpg scan_box=1500,901,1646,1011 size=700x527
2026-12-01 11:01:58 UTC  CROP  P03 P03_c03.jpg scan_box=957,492,997,532 size=700x700 on=G03
2026-12-01 11:02:00 UTC  CROP  P32 P32_c03.jpg scan_box=107,948,267,1300 size=318x700 on=page.jpg
2026-12-01 11:05:44 UTC  CROP  P31 P31_c03.jpg scan_box=27,968,132,1300 size=221x700 on=page.jpg
2026-12-01 11:05:44 UTC  CROP  P30 P30_c02.jpg scan_box=1343,99,1562,171 size=700x230 on=page.jpg
2026-12-01 11:05:44 UTC  CROP  P32 P32_c04.jpg scan_box=123,2180,211,2348 size=367x700 on=page.jpg
2026-12-01 11:06:39 UTC  READINGS  places=32 letters=45 seen_sha256=c3fc93838cc5d87ff5e42a6b811835c56538ee25ed5ba1e72ef377234459a3d0
2026-12-01 11:07:21 UTC  CROP  P03 P03_c04.jpg scan_box=562,412,742,511 size=700x385 on=G03
2026-12-01 11:07:21 UTC  CROP  P03 P03_c05.jpg scan_box=1006,500,1367,591 size=700x176 on=G03
2026-12-01 11:07:21 UTC  CROP  P24 P24_c02.jpg scan_box=1125,1829,1302,1926 size=700x384
2026-12-01 11:07:22 UTC  CROP  P31 P31_c04.jpg scan_box=0,2192,163,2360 size=679x700 on=page.jpg
2026-12-01 11:08:45 UTC  APPLY  places=32 changed=9 page_sha256=bf7d98640a21ed4199de6ec9343463c98fe7c2e272c337374170d552c91e5ea0 answers_sha256=ca46138024202d110d4e557d055524d575d726b684295e8bebaa8b03fe686f27 unknown_commands=0
2026-12-01 11:08:50 UTC  DONE  all conditions hold
2026-12-01 11:09:42 UTC  APPLY  places=32 changed=9 page_sha256=bf7d98640a21ed4199de6ec9343463c98fe7c2e272c337374170d552c91e5ea0 answers_sha256=f4d9a88d55e331ae22a0fc01f41a1a18837f94ad09d4082f175f9ad16cebc0a9 unknown_commands=0
2026-12-01 11:09:42 UTC  DONE  all conditions hold
2026-12-01 15:48:19 UTC  DONE  all conditions hold
```
