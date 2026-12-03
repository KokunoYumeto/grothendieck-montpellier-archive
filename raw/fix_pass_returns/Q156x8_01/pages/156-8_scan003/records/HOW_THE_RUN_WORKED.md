# How the run worked: Q156x8_01_156-8_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_01_156-8_003

Page: cote 156-8, scan 3. Written by tools/done.py from out/progress.log, 2026-12-03 11:56:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:44:03 UTC  PLACES  places=20 pictures=3 his=0 placed_by_map=13
2026-12-03 11:46:11 UTC  CROP  P01 P01_c01.jpg scan_box=1291,28,1403,93 size=700x406
2026-12-03 11:46:11 UTC  CROP  P02 P02_c01.jpg scan_box=1411,33,1507,95 size=700x452
2026-12-03 11:46:11 UTC  CROP  P03 P03_c01.jpg scan_box=570,134,1074,312 size=700x247
2026-12-03 11:46:11 UTC  CROP  P03 P03_c02.jpg scan_box=1085,365,1668,568 size=700x244
2026-12-03 11:46:11 UTC  CROP  P05 P05_c01.jpg scan_box=874,2109,964,2191 size=700x638 on=G03
2026-12-03 11:46:12 UTC  CROP  P07 P07_c01.jpg scan_box=324,2171,498,2233 size=700x249
2026-12-03 11:46:12 UTC  CROP  P08 P08_c01.jpg scan_box=343,2212,419,2270 size=700x534
2026-12-03 11:46:12 UTC  CROP  P09 P09_c01.jpg scan_box=702,2232,834,2302 size=700x371
2026-12-03 11:46:12 UTC  CROP  P10 P10_c01.jpg scan_box=825,2226,1557,2297 size=700x68
2026-12-03 11:46:12 UTC  CROP  P11 P11_c01.jpg scan_box=145,2272,258,2343 size=700x440
2026-12-03 11:46:13 UTC  CROP  P12 P12_c01.jpg scan_box=969,2273,1050,2340 size=700x579
2026-12-03 11:46:13 UTC  CROP  P13 P13_c01.jpg scan_box=1418,2267,1589,2335 size=700x278
2026-12-03 11:47:04 UTC  CROP  P14 P14_c01.jpg scan_box=17,176,563,572 size=700x508 on=G02
2026-12-03 11:47:04 UTC  CROP  P15 P15_c01.jpg scan_box=32,583,469,858 size=700x441 on=G02
2026-12-03 11:47:04 UTC  CROP  P16 P16_c01.jpg scan_box=19,847,677,1131 size=700x302 on=G02
2026-12-03 11:47:04 UTC  CROP  P17 P17_c01.jpg scan_box=1357,568,1674,779 size=700x466 on=G02
2026-12-03 11:47:05 UTC  CROP  P18 P18_c01.jpg scan_box=1242,898,1668,1317 size=700x688 on=G02
2026-12-03 11:47:05 UTC  CROP  P19 P19_c01.jpg scan_box=333,1083,671,1332 size=700x516 on=G02
2026-12-03 11:47:05 UTC  CROP  P20 P20_c01.jpg scan_box=293,1403,733,1693 size=700x461 on=G02
2026-12-03 11:50:58 UTC  READINGS  places=20 letters=37 seen_sha256=af3e835e6551bff2ee477f24009372bd01d871cb05756b713c066105520155e8
2026-12-03 11:51:50 UTC  CROP  P03 P03_c03.jpg scan_box=665,379,995,511 size=700x280
2026-12-03 11:51:50 UTC  CROP  P17 P17_c02.jpg scan_box=1496,572,1599,646 size=700x503 on=G02
2026-12-03 11:51:50 UTC  CROP  P10 P10_c02.jpg scan_box=830,2231,969,2296 size=700x327
2026-12-03 11:56:28 UTC  APPLY  places=20 changed=14 page_sha256=fde7b25a3d9d5c7ad77d9f8560d81076ce008409023f5a6de3cbf063e9cd9b8f answers_sha256=c61278f1fbe196a9caff13b1a45e48c5c674e31eae18c55025a7fff20b91fa90 unknown_commands=0
2026-12-03 11:56:28 UTC  DONE  all conditions hold
```
