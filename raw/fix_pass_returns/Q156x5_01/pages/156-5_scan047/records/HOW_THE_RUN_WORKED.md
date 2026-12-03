# How the run worked: Q156x5_01_156-5_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5_01_156-5_047

Page: cote 156-5, scan 47. Written by tools/done.py from out/progress.log, 2026-12-03 12:28:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 11 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 11 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 25 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, on a close-up | 13 |
| kept, without a close-up | 4 |

Changed without a close-up: P08 (none (G01 x0.77)).

## The log

```
2026-12-03 11:55:14 UTC  PLACES  places=30 pictures=4 his=0 placed_by_map=34
2026-12-03 11:56:27 UTC  CROP  P05 P05_c01.jpg scan_box=255,449,647,572 size=700x220
2026-12-03 11:56:27 UTC  CROP  P06 P06_c01.jpg scan_box=660,444,1042,562 size=700x216
2026-12-03 11:56:27 UTC  CROP  P07 P07_c01.jpg scan_box=1452,441,1644,543 size=700x372
2026-12-03 11:56:27 UTC  CROP  P10 P10_c01.jpg scan_box=1321,626,1380,697 size=582x700
2026-12-03 11:56:28 UTC  CROP  P11 P11_c01.jpg scan_box=1121,722,1256,794 size=700x373 on=G02
2026-12-03 11:56:28 UTC  CROP  P12 P12_c01.jpg scan_box=238,866,495,1029 size=700x444
2026-12-03 11:56:28 UTC  CROP  P13 P13_c01.jpg scan_box=447,978,805,1108 size=700x254
2026-12-03 11:56:28 UTC  CROP  P14 P14_c01.jpg scan_box=245,1109,594,1194 size=700x170
2026-12-03 11:56:28 UTC  CROP  P15 P15_c01.jpg scan_box=1377,1041,1505,1202 size=557x700
2026-12-03 11:56:28 UTC  CROP  P17 P17_c01.jpg scan_box=1344,1235,1476,1338 size=700x546
2026-12-03 11:56:28 UTC  CROP  P18 P18_c01.jpg scan_box=609,1343,766,1443 size=700x446
2026-12-03 11:56:29 UTC  CROP  P20 P20_c01.jpg scan_box=1130,1344,1490,1442 size=700x191
2026-12-03 11:56:29 UTC  CROP  P21 P21_c01.jpg scan_box=1378,1410,1461,1488 size=700x658
2026-12-03 11:56:29 UTC  CROP  P22 P22_c01.jpg scan_box=893,1536,1191,1635 size=700x233
2026-12-03 11:56:29 UTC  CROP  P23 P23_c01.jpg scan_box=297,1782,597,1861 size=700x184 on=G04
2026-12-03 11:56:29 UTC  CROP  P24 P24_c01.jpg scan_box=1042,1751,1194,1817 size=700x304 on=G04
2026-12-03 11:56:29 UTC  CROP  P25 P25_c01.jpg scan_box=1207,1702,1302,1790 size=700x648 on=G04
2026-12-03 11:56:30 UTC  CROP  P26 P26_c01.jpg scan_box=1463,1697,1564,1786 size=700x617 on=G04
2026-12-03 11:56:30 UTC  CROP  P27 P27_c01.jpg scan_box=383,1883,484,1936 size=700x367
2026-12-03 11:56:30 UTC  CROP  P28 P28_c01.jpg scan_box=880,1827,992,1885 size=700x362 on=G04
2026-12-03 11:56:30 UTC  CROP  P29 P29_c01.jpg scan_box=254,1926,520,2049 size=700x324
2026-12-03 11:56:30 UTC  CROP  P31 P31_c01.jpg scan_box=705,1924,786,2047 size=461x700
2026-12-03 11:56:30 UTC  CROP  P32 P32_c01.jpg scan_box=538,2016,648,2110 size=700x598
2026-12-03 11:56:30 UTC  CROP  P33 P33_c01.jpg scan_box=1067,1981,1387,2060 size=700x173
2026-12-03 11:56:31 UTC  CROP  P34 P34_c01.jpg scan_box=712,2166,881,2239 size=700x302
2026-12-03 11:58:32 UTC  READINGS  places=30 letters=59 seen_sha256=96e48d9a20b2bf6727be5bb492abd25a48a673f820ada38d687b69668719e80a
2026-12-03 11:59:22 UTC  CROP  P13 P13_c02.jpg scan_box=483,977,580,1053 size=700x548
2026-12-03 11:59:22 UTC  CROP  P05 P05_c02.jpg scan_box=545,454,629,532 size=700x650
2026-12-03 12:00:59 UTC  APPLY  places=30 changed=14 page_sha256=eaaaa39b6fd1aab2451eb92d151dabf1b056280c8d95a6779099557021f425d9 answers_sha256=6d9133dd68f74f98d0f1e922e1479376c424900a35368aed71800515d5fbc181 unknown_commands=0
2026-12-03 12:00:59 UTC  DONE  all conditions hold
2026-12-03 12:21:29 UTC  APPLY  places=30 changed=13 page_sha256=3840312222109b14cfe0ae499b0d84477518a2587f0f3e3137263e01892edd08 answers_sha256=6b1cdbe7bade492518f5789a7fbc959fdb60e22e29228ae7b35ebb451c1da156 unknown_commands=0
2026-12-03 12:21:29 UTC  DONE  all conditions hold
2026-12-03 12:28:13 UTC  DONE  all conditions hold
```
