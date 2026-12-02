# How the run worked: P84_08_84_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_08_84_044

Page: cote 84, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 08:37:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 17 |
| low | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:07:13 UTC  PLACES  places=25 pictures=7 his=0 placed_by_map=27
2026-12-02 08:08:56 UTC  CROP  P01 P01_c01.jpg scan_box=41,115,469,217 size=700x167
2026-12-02 08:08:56 UTC  CROP  P02 P02_c01.jpg scan_box=575,115,720,199 size=700x406
2026-12-02 08:08:57 UTC  CROP  P03 P03_c01.jpg scan_box=1059,117,1296,205 size=700x260
2026-12-02 08:08:57 UTC  CROP  P04 P04_c01.jpg scan_box=809,209,1084,355 size=700x372
2026-12-02 08:08:57 UTC  CROP  P04 P04_c02.jpg scan_box=1395,213,1664,311 size=700x255
2026-12-02 08:08:58 UTC  CROP  P05 P05_c01.jpg scan_box=591,358,824,433 size=700x225
2026-12-02 08:08:58 UTC  CROP  P06 P06_c01.jpg scan_box=600,426,1123,498 size=700x96
2026-12-02 08:08:58 UTC  CROP  P07 P07_c01.jpg scan_box=784,484,1171,574 size=700x163
2026-12-02 08:08:59 UTC  CROP  P07 P07_c02.jpg scan_box=1145,460,1611,553 size=700x140
2026-12-02 08:08:59 UTC  CROP  P08 P08_c01.jpg scan_box=849,645,1211,778 size=700x257
2026-12-02 08:09:00 UTC  CROP  P09 P09_c01.jpg scan_box=537,818,609,887 size=700x671
2026-12-02 08:09:00 UTC  CROP  P10 P10_c01.jpg scan_box=793,809,877,876 size=700x558
2026-12-02 08:09:00 UTC  CROP  P11 P11_c01.jpg scan_box=1066,785,1394,856 size=700x152
2026-12-02 08:09:01 UTC  CROP  P15 P15_c01.jpg scan_box=572,1101,970,1207 size=700x186
2026-12-02 08:09:01 UTC  CROP  P16 P16_c01.jpg scan_box=369,1210,496,1286 size=700x419
2026-12-02 08:09:02 UTC  CROP  P17 P17_c01.jpg scan_box=497,1210,620,1286 size=700x433
2026-12-02 08:09:02 UTC  CROP  P19 P19_c01.jpg scan_box=596,1283,999,1357 size=700x129
2026-12-02 08:09:02 UTC  CROP  P19 P19_c02.jpg scan_box=1193,1233,1535,1324 size=700x186
2026-12-02 08:09:03 UTC  CROP  P19 P19_c03.jpg scan_box=1271,1328,1661,1502 size=700x312
2026-12-02 08:09:03 UTC  CROP  P20 P20_c01.jpg scan_box=317,1540,715,1641 size=700x178
2026-12-02 08:09:03 UTC  CROP  P20 P20_c02.jpg scan_box=1047,1513,1371,1598 size=700x184
2026-12-02 08:09:04 UTC  CROP  P21 P21_c01.jpg scan_box=135,1734,222,1792 size=700x467
2026-12-02 08:09:04 UTC  CROP  P22 P22_c01.jpg scan_box=475,1689,789,1772 size=700x185
2026-12-02 08:09:05 UTC  CROP  P23 P23_c01.jpg scan_box=836,1686,1007,1759 size=700x299
2026-12-02 08:09:05 UTC  CROP  P27 P27_c01.jpg scan_box=266,1954,452,2022 size=700x256
2026-12-02 08:09:05 UTC  CROP  P27 P27_c02.jpg scan_box=586,1955,1248,2075 size=700x127
2026-12-02 08:09:06 UTC  CROP  P28 P28_c01.jpg scan_box=600,2089,911,2284 size=700x439
2026-12-02 08:09:06 UTC  CROP  P28 P28_c02.jpg scan_box=982,2110,1315,2222 size=700x235
2026-12-02 08:09:06 UTC  CROP  P29 P29_c01.jpg scan_box=566,1575,858,1735 size=700x384 on=page.jpg
2026-12-02 08:09:07 UTC  CROP  P30 P30_c01.jpg scan_box=99,1012,663,1220 size=700x258 on=page.jpg
2026-12-02 08:09:07 UTC  CROP  P31 P31_c01.jpg scan_box=19,1248,411,1647 size=688x700 on=page.jpg
2026-12-02 08:09:08 UTC  CROP  P32 P32_c01.jpg scan_box=243,1188,659,1512 size=700x545 on=page.jpg
2026-12-02 08:10:36 UTC  CROP  P06 P06_c02.jpg scan_box=937,412,1074,464 size=700x266
2026-12-02 08:10:36 UTC  CROP  P19 P19_c04.jpg scan_box=835,1342,1190,1521 size=700x353
2026-12-02 08:11:18 UTC  READINGS  places=25 letters=50 seen_sha256=026e92cc5e5563d9216e3cf1fe1c77d9bd0bbc6f59f14d8272dca33e1db11f7e
2026-12-02 08:12:21 UTC  CROP  P32 P32_c02.jpg scan_box=596,1606,853,1705 size=700x270 on=G05
2026-12-02 08:12:22 UTC  CROP  X01 X01_c01.jpg scan_box=804,132,942,190 size=700x294 on=G01
2026-12-02 08:15:35 UTC  APPLY-STOPPED  rows P15 and P30 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-02 08:16:03 UTC  APPLY  places=25 changed=9 page_sha256=90e8da44b4f1a49680ea3501ba09c89a1b42909b3afa219aed7ff8665802bf7a answers_sha256=523207d863941f56b99f3adebe573529ea01fc9584177e2dea88e9a06b3f9c33 unknown_commands=0
2026-12-02 08:16:03 UTC  DONE  all conditions hold
2026-12-02 08:33:30 UTC  APPLY  places=25 changed=9 page_sha256=90e8da44b4f1a49680ea3501ba09c89a1b42909b3afa219aed7ff8665802bf7a answers_sha256=6c57465d5263ce19f1754608fb0721730835641fb71e4c3a6c47500554573b67 unknown_commands=0
2026-12-02 08:33:30 UTC  DONE  all conditions hold
2026-12-02 08:35:37 UTC  APPLY  places=25 changed=9 page_sha256=90e8da44b4f1a49680ea3501ba09c89a1b42909b3afa219aed7ff8665802bf7a answers_sha256=6c57465d5263ce19f1754608fb0721730835641fb71e4c3a6c47500554573b67 unknown_commands=0
2026-12-02 08:35:37 UTC  DONE  all conditions hold
2026-12-02 08:37:22 UTC  DONE  all conditions hold
```
