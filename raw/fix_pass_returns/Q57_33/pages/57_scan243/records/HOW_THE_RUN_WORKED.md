# How the run worked: Q57_33_57_243

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_33_57_243

Page: cote 57, scan 243. Written by tools/done.py from out/progress.log, 2026-12-03 12:43:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 6 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:30:44 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=24
2026-12-03 12:32:37 UTC  CROP  P04 P04_c01.jpg scan_box=894,180,1205,296 size=700x261
2026-12-03 12:32:37 UTC  CROP  P05 P05_c01.jpg scan_box=323,305,938,376 size=700x81
2026-12-03 12:32:38 UTC  CROP  P06 P06_c01.jpg scan_box=937,296,1155,378 size=700x263
2026-12-03 12:32:38 UTC  CROP  P07 P07_c01.jpg scan_box=693,386,1127,451 size=700x105
2026-12-03 12:32:38 UTC  CROP  P08 P08_c01.jpg scan_box=863,647,1536,718 size=700x74
2026-12-03 12:32:38 UTC  CROP  P08 P08_c02.jpg scan_box=529,740,740,803 size=700x209
2026-12-03 12:32:38 UTC  CROP  P09 P09_c01.jpg scan_box=964,1016,1363,1132 size=700x204
2026-12-03 12:32:38 UTC  CROP  P09 P09_c02.jpg scan_box=1415,1009,1591,1137 size=700x509
2026-12-03 12:32:39 UTC  CROP  P09 P09_c03.jpg scan_box=393,1133,1010,1224 size=700x103
2026-12-03 12:32:39 UTC  CROP  P10 P10_c01.jpg scan_box=384,1249,640,1330 size=700x221
2026-12-03 12:32:39 UTC  CROP  P12 P12_c01.jpg scan_box=1386,1249,1637,1336 size=700x243
2026-12-03 12:32:39 UTC  CROP  P13 P13_c01.jpg scan_box=427,1547,807,1621 size=700x136
2026-12-03 12:32:39 UTC  CROP  P13 P13_c02.jpg scan_box=806,1523,1092,1632 size=700x267
2026-12-03 12:32:39 UTC  CROP  P13 P13_c03.jpg scan_box=1138,1516,1493,1629 size=700x223
2026-12-03 12:32:39 UTC  CROP  P15 P15_c01.jpg scan_box=1461,1660,1667,1758 size=700x333
2026-12-03 12:32:40 UTC  CROP  P16 P16_c01.jpg scan_box=748,1769,875,1831 size=700x342
2026-12-03 12:32:40 UTC  CROP  P17 P17_c01.jpg scan_box=1001,1823,1101,1917 size=700x658
2026-12-03 12:32:40 UTC  CROP  P18 P18_c01.jpg scan_box=1108,1825,1442,1917 size=700x193
2026-12-03 12:32:40 UTC  CROP  P21 P21_c01.jpg scan_box=615,2011,799,2085 size=700x282
2026-12-03 12:32:40 UTC  CROP  P22 P22_c01.jpg scan_box=1202,1980,1610,2068 size=700x151
2026-12-03 12:32:40 UTC  CROP  P23 P23_c01.jpg scan_box=995,2076,1261,2127 size=700x134
2026-12-03 12:32:41 UTC  CROP  P24 P24_c01.jpg scan_box=1254,2070,1413,2129 size=700x260
2026-12-03 12:32:41 UTC  CROP  P25 P25_c01.jpg scan_box=71,1491,346,1771 size=688x700 on=G04
2026-12-03 12:34:25 UTC  CROP  P12 P12_c02.jpg scan_box=1220,1241,1434,1318 size=700x252
2026-12-03 12:35:13 UTC  READINGS  places=21 letters=42 seen_sha256=a18233c679b7c78a8dd3835fa4986c742e5789ddc41ab7b25ed73d8c6ee930cd
2026-12-03 12:39:36 UTC  CROP  X01 X01_c01.jpg scan_box=1446,1278,1679,1347 size=700x207 on=page.jpg
2026-12-03 12:41:21 UTC  APPLY  places=21 changed=13 page_sha256=bed432812852e81dc2e0c73ce82f99208b9746545ba22c02edbc73aed66c1050 answers_sha256=fa5a5803e3fcccd7cac6d26e57811c5e7c4a8664de35dd0da7354afa1f2f0c02 unknown_commands=0
2026-12-03 12:41:22 UTC  DONE  all conditions hold
2026-12-03 12:43:12 UTC  DONE  all conditions hold
```
