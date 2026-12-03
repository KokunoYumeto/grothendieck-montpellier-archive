# How the run worked: Q156x9_01_156-9_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_01_156-9_002

Page: cote 156-9, scan 2. Written by tools/done.py from out/progress.log, 2026-12-03 09:27:12 UTC.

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
| a letter | 4 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:42:59 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=15
2026-12-03 08:44:09 UTC  CROP  P01 P01_c01.jpg scan_box=1370,56,1475,133 size=700x513
2026-12-03 08:44:09 UTC  CROP  P02 P02_c01.jpg scan_box=131,582,508,727 size=700x269
2026-12-03 08:44:09 UTC  CROP  P02 P02_c02.jpg scan_box=531,400,1049,713 size=700x423
2026-12-03 08:44:09 UTC  CROP  P02 P02_c03.jpg scan_box=692,757,979,902 size=700x354
2026-12-03 08:44:09 UTC  CROP  P02 P02_c04.jpg scan_box=1096,1064,1504,1232 size=700x288
2026-12-03 08:44:10 UTC  CROP  P03 P03_c01.jpg scan_box=263,1672,620,1760 size=700x173
2026-12-03 08:44:10 UTC  CROP  P04 P04_c01.jpg scan_box=1061,1698,1140,1743 size=700x399
2026-12-03 08:44:10 UTC  CROP  P05 P05_c01.jpg scan_box=608,1775,854,1828 size=700x151
2026-12-03 08:44:10 UTC  CROP  P06 P06_c01.jpg scan_box=270,1850,1264,1939 size=700x63
2026-12-03 08:44:10 UTC  CROP  P07 P07_c01.jpg scan_box=608,1927,810,2004 size=700x267
2026-12-03 08:44:10 UTC  CROP  P08 P08_c01.jpg scan_box=1053,1926,1639,1996 size=700x84
2026-12-03 08:44:10 UTC  CROP  P09 P09_c01.jpg scan_box=286,2045,469,2113 size=700x260
2026-12-03 08:44:11 UTC  CROP  P10 P10_c01.jpg scan_box=680,2155,820,2212 size=700x285
2026-12-03 08:44:11 UTC  CROP  P11 P11_c01.jpg scan_box=260,2248,754,2316 size=700x96
2026-12-03 08:44:11 UTC  CROP  P13 P13_c01.jpg scan_box=884,2282,1327,2334 size=700x82
2026-12-03 08:44:11 UTC  CROP  P14 P14_c01.jpg scan_box=308,2348,662,2412 size=700x127
2026-12-03 08:44:11 UTC  CROP  P15 P15_c01.jpg scan_box=338,2384,1170,2443 size=700x50
2026-12-03 08:44:11 UTC  CROP  P16 P16_c01.jpg scan_box=1258,193,1682,323 size=700x215 on=G02
2026-12-03 08:44:11 UTC  CROP  P17 P17_c01.jpg scan_box=1294,761,1634,1109 size=684x700 on=G02
2026-12-03 08:45:48 UTC  READINGS  places=16 letters=30 seen_sha256=5d7a02780eeaeef45229d8ae76532fcd4e5eae60fec8d816994c23b86b8c498c
2026-12-03 08:48:55 UTC  CROP  X01 X01_c01.jpg scan_box=1214,1920,1642,2017 size=700x159 on=G03
2026-12-03 08:48:55 UTC  CROP  X02 X02_c01.jpg scan_box=1559,2389,1677,2453 size=700x380 on=G04
2026-12-03 08:51:26 UTC  APPLY  places=16 changed=15 page_sha256=4645513f2f9ace3bceebb01e89c0a8e544ca8fd39fcff6d7f3047085c81d8d65 answers_sha256=1a171fdbd67b34241d57a4e26a91aa8c06e9c405409cf45e2f608e85514283d5 unknown_commands=0
2026-12-03 08:51:26 UTC  DONE  all conditions hold
2026-12-03 09:26:20 UTC  APPLY  places=16 changed=15 page_sha256=ea596ed3202c65f6fbc0056f787759fc73e5bf672ae753eea43076e4d8890ecc answers_sha256=b4d4414b5a82643c31bf3811d3405ebe24633090a3137711a64d8b1fc400c9b2 unknown_commands=1
2026-12-03 09:26:20 UTC  DONE  all conditions hold
2026-12-03 09:27:12 UTC  DONE  all conditions hold
```
