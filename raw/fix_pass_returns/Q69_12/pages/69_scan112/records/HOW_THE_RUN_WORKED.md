# How the run worked: Q69_12_69_112

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q69_12_69_112

Page: cote 69, scan 112. Written by tools/done.py from out/progress.log, 2026-12-02 13:07:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 9 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:46:56 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=16
2026-12-02 12:49:06 UTC  CROP  P01 P01_c01.jpg scan_box=851,2072,1153,2156 size=700x195 on=G05
2026-12-02 12:49:06 UTC  CROP  P02 P02_c01.jpg scan_box=453,2012,657,2086 size=700x254 on=G05
2026-12-02 12:49:07 UTC  CROP  P02 P02_c02.jpg scan_box=472,1946,687,2005 size=700x192 on=G05
2026-12-02 12:49:08 UTC  CROP  P03 P03_c01.jpg scan_box=223,1764,583,1956 size=700x373 on=G05
2026-12-02 12:49:08 UTC  CROP  P03 P03_c02.jpg scan_box=212,1468,605,1700 size=700x413 on=G04
2026-12-02 12:49:09 UTC  CROP  P04 P04_c01.jpg scan_box=893,1252,1140,1514 size=660x700 on=G03
2026-12-02 12:49:09 UTC  CROP  P05 P05_c01.jpg scan_box=987,1053,1145,1140 size=700x385 on=G03
2026-12-02 12:49:10 UTC  CROP  P06 P06_c01.jpg scan_box=974,1005,1141,1074 size=700x289 on=G03
2026-12-02 12:49:10 UTC  CROP  P07 P07_c01.jpg scan_box=820,975,959,1032 size=700x287 on=G03
2026-12-02 12:49:11 UTC  CROP  P08 P08_c01.jpg scan_box=924,919,1015,980 size=700x469 on=G03
2026-12-02 12:49:12 UTC  CROP  P09 P09_c01.jpg scan_box=933,860,1011,921 size=700x547 on=G03
2026-12-02 12:49:12 UTC  CROP  P10 P10_c01.jpg scan_box=379,940,744,1363 size=604x700 on=G03
2026-12-02 12:49:13 UTC  CROP  P11 P11_c01.jpg scan_box=157,891,383,1479 size=269x700 on=G03
2026-12-02 12:49:13 UTC  CROP  P12 P12_c01.jpg scan_box=877,590,1058,648 size=700x224 on=G02
2026-12-02 12:49:14 UTC  CROP  P13 P13_c01.jpg scan_box=910,541,1053,597 size=700x274 on=G02
2026-12-02 12:49:14 UTC  CROP  P14 P14_c01.jpg scan_box=907,489,1058,547 size=700x269 on=G02
2026-12-02 12:49:15 UTC  CROP  P15 P15_c01.jpg scan_box=980,420,1056,503 size=641x700 on=G01
2026-12-02 12:49:15 UTC  CROP  P16 P16_c01.jpg scan_box=259,472,589,813 size=677x700 on=G02
2026-12-02 12:49:16 UTC  CROP  P17 P17_c01.jpg scan_box=1270,929,1334,998 size=649x700 on=G03
2026-12-02 12:49:16 UTC  CROP  P18 P18_c01.jpg scan_box=559,890,682,1012 size=700x694 on=G03
2026-12-02 12:51:42 UTC  READINGS  places=18 letters=34 seen_sha256=752d3755a30cbb706aafefa50362f618a0319c29f07e248ab79aedff3b10a043
2026-12-02 12:52:02 UTC  CROP  P02 P02_c03.jpg scan_box=804,1773,1099,2020 size=700x586 on=G05
2026-12-02 12:52:02 UTC  CROP  P03 P03_c03.jpg scan_box=217,1718,575,1783 size=700x127 on=G04
2026-12-02 12:52:03 UTC  CROP  P15 P15_c02.jpg scan_box=979,378,1078,501 size=563x700 on=page.jpg
2026-12-02 12:57:44 UTC  APPLY  places=18 changed=13 page_sha256=b50583f3da90d3ae25317d129b4848557d4896c33c3dab3372b33ea83faa4c2b answers_sha256=dbc2d5fec115107353f374a3cf879cf941ab43d96be2113783438dcd982f9203 unknown_commands=0
2026-12-02 12:57:45 UTC  DONE  all conditions hold
2026-12-02 13:07:05 UTC  DONE  all conditions hold
```
