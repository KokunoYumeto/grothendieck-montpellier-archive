# How the run worked: N34_03_34_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_03_34_035

Page: cote 34, scan 35. Written by tools/done.py from out/progress.log, 2026-12-01 18:25:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:41:18 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=15
2026-12-01 17:43:29 UTC  CROP  P01 P01_c01.jpg scan_box=1010,36,1122,92 size=700x350
2026-12-01 17:43:30 UTC  CROP  P09 P09_c01.jpg scan_box=664,683,1029,769 size=700x165
2026-12-01 17:43:30 UTC  CROP  P13 P13_c01.jpg scan_box=1204,786,1630,935 size=700x245
2026-12-01 17:43:31 UTC  CROP  P16 P16_c01.jpg scan_box=255,1161,605,1235 size=700x148
2026-12-01 17:43:31 UTC  CROP  P17 P17_c01.jpg scan_box=794,1092,1032,1186 size=700x276
2026-12-01 17:43:32 UTC  CROP  P18 P18_c01.jpg scan_box=1128,1070,1383,1161 size=700x250
2026-12-01 17:43:32 UTC  CROP  P20 P20_c01.jpg scan_box=1081,1144,1334,1218 size=700x205
2026-12-01 17:43:34 UTC  CROP  P20 P20_c02.jpg scan_box=1038,1275,1268,1355 size=700x243
2026-12-01 17:43:35 UTC  CROP  P21 P21_c01.jpg scan_box=250,1474,523,1560 size=700x221
2026-12-01 17:43:36 UTC  CROP  P26 P26_c01.jpg scan_box=644,1636,1003,1742 size=700x207
2026-12-01 17:43:38 UTC  CROP  P27 P27_c01.jpg scan_box=486,1712,862,1806 size=700x175
2026-12-01 17:43:40 UTC  CROP  P32 P32_c01.jpg scan_box=1116,1755,1621,1856 size=700x140
2026-12-01 17:43:42 UTC  CROP  P35 P35_c01.jpg scan_box=744,2007,1019,2098 size=700x232
2026-12-01 17:43:43 UTC  CROP  P36 P36_c01.jpg scan_box=1008,1997,1452,2104 size=700x169
2026-12-01 17:43:45 UTC  CROP  P38 P38_c01.jpg scan_box=19,1750,287,2009 size=700x676
2026-12-01 17:43:47 UTC  CROP  P38 P38_c02.jpg scan_box=27,1937,285,2140 size=700x551
2026-12-01 17:45:09 UTC  READINGS  places=15 letters=29 seen_sha256=5d9ae1f050d7511bdc9789c9c60f7cc7a9ec0554462200b3b6d2f6f185db9ac8
2026-12-01 17:46:33 UTC  CROP  P20 P20_c03.jpg scan_box=785,1305,904,1381 size=700x447
2026-12-01 17:46:35 UTC  CROP  P38 P38_c03.jpg scan_box=172,1845,279,1915 size=700x458
2026-12-01 17:48:20 UTC  APPLY  places=15 changed=6 page_sha256=2a5274945ba397d4e959641c6c79448cece9d920d0d4a29167c31f2ac907b447 answers_sha256=d10ca2b699dcd01c5e6b830bb18f37e938762b49d69def0031b5052f2b5219ef unknown_commands=0
2026-12-01 17:48:21 UTC  DONE  all conditions hold
2026-12-01 18:25:38 UTC  DONE  all conditions hold
```
