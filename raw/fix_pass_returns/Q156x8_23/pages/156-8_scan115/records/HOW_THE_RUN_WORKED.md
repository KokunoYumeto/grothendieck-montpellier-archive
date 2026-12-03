# How the run worked: Q156x8_23_156-8_115

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_23_156-8_115

Page: cote 156-8, scan 115. Written by tools/done.py from out/progress.log, 2026-12-03 14:11:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:04:35 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=29
2026-12-03 14:06:00 UTC  CROP  P01 P01_c01.jpg scan_box=682,113,887,202 size=700x304
2026-12-03 14:06:00 UTC  CROP  P01 P01_c02.jpg scan_box=880,47,1137,210 size=700x444
2026-12-03 14:06:01 UTC  CROP  P03 P03_c01.jpg scan_box=1371,193,1638,291 size=700x257
2026-12-03 14:06:01 UTC  CROP  P05 P05_c01.jpg scan_box=1238,324,1470,395 size=700x214
2026-12-03 14:06:01 UTC  CROP  P07 P07_c01.jpg scan_box=301,461,443,578 size=700x577
2026-12-03 14:06:01 UTC  CROP  P09 P09_c01.jpg scan_box=457,622,1107,720 size=700x106
2026-12-03 14:06:01 UTC  CROP  P10 P10_c01.jpg scan_box=517,698,671,775 size=700x350
2026-12-03 14:06:02 UTC  CROP  P11 P11_c01.jpg scan_box=1111,666,1426,737 size=700x158
2026-12-03 14:06:02 UTC  CROP  P12 P12_c01.jpg scan_box=690,758,1028,879 size=700x251
2026-12-03 14:06:02 UTC  CROP  P13 P13_c01.jpg scan_box=294,987,721,1096 size=700x179
2026-12-03 14:06:02 UTC  CROP  P14 P14_c01.jpg scan_box=1202,873,1591,995 size=700x220
2026-12-03 14:06:02 UTC  CROP  P15 P15_c01.jpg scan_box=1553,947,1630,1027 size=674x700
2026-12-03 14:06:02 UTC  CROP  P17 P17_c01.jpg scan_box=437,1107,599,1157 size=700x216
2026-12-03 14:06:03 UTC  CROP  P19 P19_c01.jpg scan_box=687,1133,870,1221 size=700x337
2026-12-03 14:06:03 UTC  CROP  P24 P24_c01.jpg scan_box=897,1786,1132,1861 size=700x223
2026-12-03 14:06:03 UTC  CROP  P26 P26_c01.jpg scan_box=1450,1734,1598,1811 size=700x364
2026-12-03 14:06:03 UTC  CROP  P27 P27_c01.jpg scan_box=1203,1836,1443,1948 size=700x327
2026-12-03 14:06:03 UTC  CROP  P28 P28_c01.jpg scan_box=365,1942,707,2031 size=700x182
2026-12-03 14:06:03 UTC  CROP  P29 P29_c01.jpg scan_box=559,2181,827,2359 size=700x465
2026-12-03 14:06:04 UTC  CROP  P29 P29_c02.jpg scan_box=819,2116,1136,2303 size=700x413
2026-12-03 14:06:04 UTC  CROP  P30 P30_c01.jpg scan_box=1381,2239,1656,2355 size=700x295 on=G04
2026-12-03 14:08:14 UTC  READINGS  places=20 letters=36 seen_sha256=308e48dd166f898d7eea89ced9369e4dc9e9d2cc37387a92f0d65191f17ab48c
2026-12-03 14:09:53 UTC  CROP  X01 X01_c01.jpg scan_box=620,2061,857,2150 size=700x263 on=G04
2026-12-03 14:11:51 UTC  APPLY  places=20 changed=8 page_sha256=d031b1452dd08df43e0fedc622a084d0957b8db1a5cc5969df2df593bb378f21 answers_sha256=68d289c4a48279fff825b2c86965385ad47c183ee4c36fdda086d477620211f7 unknown_commands=0
2026-12-03 14:11:51 UTC  DONE  all conditions hold
```
