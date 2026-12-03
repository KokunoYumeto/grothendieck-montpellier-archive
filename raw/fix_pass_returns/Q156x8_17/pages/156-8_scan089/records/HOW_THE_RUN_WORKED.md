# How the run worked: Q156x8_17_156-8_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_17_156-8_089

Page: cote 156-8, scan 89. Written by tools/done.py from out/progress.log, 2026-12-03 14:19:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 6 |
| SKELETON | 8 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:04:27 UTC  PLACES  places=21 pictures=3 his=0 placed_by_map=19
2026-12-03 14:05:11 UTC  CROP  P01 P01_c01.jpg scan_box=653,224,987,308 size=700x176
2026-12-03 14:05:11 UTC  CROP  P02 P02_c01.jpg scan_box=712,329,838,414 size=700x472
2026-12-03 14:05:11 UTC  CROP  P03 P03_c01.jpg scan_box=1026,304,1326,404 size=700x233
2026-12-03 14:05:11 UTC  CROP  P04 P04_c01.jpg scan_box=416,434,592,492 size=700x231
2026-12-03 14:05:12 UTC  CROP  P05 P05_c01.jpg scan_box=1246,499,1390,591 size=700x447
2026-12-03 14:05:12 UTC  CROP  P06 P06_c01.jpg scan_box=495,630,650,690 size=700x271
2026-12-03 14:05:12 UTC  CROP  P07 P07_c01.jpg scan_box=1455,577,1659,666 size=700x305
2026-12-03 14:05:12 UTC  CROP  P08 P08_c01.jpg scan_box=1132,979,1560,1051 size=700x118
2026-12-03 14:05:12 UTC  CROP  P09 P09_c01.jpg scan_box=254,1215,635,1323 size=700x198
2026-12-03 14:05:13 UTC  CROP  P10 P10_c01.jpg scan_box=323,1504,411,1567 size=700x501
2026-12-03 14:05:13 UTC  CROP  P11 P11_c01.jpg scan_box=1077,1438,1356,1512 size=700x186
2026-12-03 14:05:13 UTC  CROP  P12 P12_c01.jpg scan_box=1380,1619,1486,1688 size=700x456
2026-12-03 14:05:13 UTC  CROP  P13 P13_c01.jpg scan_box=456,1694,1046,1785 size=700x108
2026-12-03 14:05:13 UTC  CROP  P14 P14_c01.jpg scan_box=475,1817,677,1880 size=700x218
2026-12-03 14:05:13 UTC  CROP  P15 P15_c01.jpg scan_box=1101,1758,1479,1835 size=700x143
2026-12-03 14:05:14 UTC  CROP  P16 P16_c01.jpg scan_box=819,1853,1115,1912 size=700x140
2026-12-03 14:05:14 UTC  CROP  P17 P17_c01.jpg scan_box=924,1869,1441,1953 size=700x114
2026-12-03 14:05:14 UTC  CROP  P18 P18_c01.jpg scan_box=467,1986,724,2036 size=700x136
2026-12-03 14:05:14 UTC  CROP  P19 P19_c01.jpg scan_box=847,1957,919,2012 size=700x535
2026-12-03 14:05:14 UTC  CROP  P20 P20_c01.jpg scan_box=1198,1953,1342,2045 size=700x447
2026-12-03 14:05:15 UTC  CROP  P21 P21_c01.jpg scan_box=45,2010,249,2137 size=700x436 on=G03
2026-12-03 14:05:15 UTC  CROP  P13 P13_c02.jpg scan_box=616,1694,1042,1756 size=700x102
2026-12-03 14:05:44 UTC  CROP  P13 P13_c03.jpg scan_box=927,1620,1072,1698 size=700x377
2026-12-03 14:05:44 UTC  CROP  P15 P15_c02.jpg scan_box=1326,1833,1474,1896 size=700x298
2026-12-03 14:07:40 UTC  READINGS  places=21 letters=39 seen_sha256=2ff7dc5b06abdfd02ec0721c9886ebd0b6241b461add316982efbc25d3723ee2
2026-12-03 14:10:54 UTC  APPLY  places=21 changed=6 page_sha256=58ff18bce29d5f1f9d8bd1b2ae8cea0c3d87e73ce95e3dd4363b0cbf5ab5189b answers_sha256=d4d4c5911439fb1dfeb7d6afecfc4060bafae1e2aee5fab96ebbe16abed9eae4 unknown_commands=0
2026-12-03 14:10:54 UTC  DONE  all conditions hold
2026-12-03 14:19:52 UTC  DONE  all conditions hold
```
