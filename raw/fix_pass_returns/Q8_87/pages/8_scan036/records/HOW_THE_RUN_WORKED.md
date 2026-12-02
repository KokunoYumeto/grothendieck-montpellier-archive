# How the run worked: Q8_87_8_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q8_87_8_036

Page: cote 8, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 09:21:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:49:15 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=37
2026-12-02 08:50:28 UTC  CROP  P03 P03_c01.jpg scan_box=580,93,940,186 size=700x181
2026-12-02 08:50:28 UTC  CROP  P04 P04_c01.jpg scan_box=1077,175,1237,232 size=700x249
2026-12-02 08:50:28 UTC  CROP  P06 P06_c01.jpg scan_box=1090,278,1353,344 size=700x176
2026-12-02 08:50:28 UTC  CROP  P08 P08_c01.jpg scan_box=867,461,979,555 size=700x588
2026-12-02 08:50:28 UTC  CROP  P09 P09_c01.jpg scan_box=922,495,1018,563 size=700x496
2026-12-02 08:50:29 UTC  CROP  P10 P10_c01.jpg scan_box=1008,448,1274,538 size=700x237
2026-12-02 08:50:29 UTC  CROP  P13 P13_c01.jpg scan_box=1100,609,1553,721 size=700x173
2026-12-02 08:50:29 UTC  CROP  P16 P16_c01.jpg scan_box=1002,894,1278,997 size=700x261
2026-12-02 08:50:29 UTC  CROP  P17 P17_c01.jpg scan_box=793,1019,950,1074 size=700x245
2026-12-02 08:50:29 UTC  CROP  P20 P20_c01.jpg scan_box=1440,1165,1539,1229 size=700x453
2026-12-02 08:50:29 UTC  CROP  P25 P25_c01.jpg scan_box=289,1509,856,1603 size=700x116
2026-12-02 08:50:29 UTC  CROP  P26 P26_c01.jpg scan_box=468,1575,586,1638 size=700x374
2026-12-02 08:50:30 UTC  CROP  P28 P28_c01.jpg scan_box=1366,1542,1592,1623 size=700x251
2026-12-02 08:50:30 UTC  CROP  P29 P29_c01.jpg scan_box=296,1683,533,1756 size=700x216
2026-12-02 08:50:30 UTC  CROP  P30 P30_c01.jpg scan_box=604,1683,793,1745 size=700x230
2026-12-02 08:50:30 UTC  CROP  P31 P31_c01.jpg scan_box=1159,1652,1290,1704 size=700x278
2026-12-02 08:50:30 UTC  CROP  P32 P32_c01.jpg scan_box=192,1741,394,1823 size=700x284
2026-12-02 08:50:30 UTC  CROP  P33 P33_c01.jpg scan_box=693,1724,985,1801 size=700x185
2026-12-02 08:50:31 UTC  CROP  P34 P34_c01.jpg scan_box=239,1840,501,1939 size=700x265
2026-12-02 08:50:31 UTC  CROP  P35 P35_c01.jpg scan_box=889,1843,993,1906 size=700x424
2026-12-02 08:50:31 UTC  CROP  P36 P36_c01.jpg scan_box=643,1917,1214,1981 size=700x78
2026-12-02 08:50:31 UTC  CROP  P38 P38_c01.jpg scan_box=32,1222,254,1422 size=700x631
2026-12-02 08:50:31 UTC  CROP  P38 P38_c02.jpg scan_box=32,1386,254,1636 size=622x700
2026-12-02 08:51:37 UTC  CROP  P03 P03_c02.jpg scan_box=1039,114,1295,181 size=700x183
2026-12-02 08:51:37 UTC  CROP  P36 P36_c02.jpg scan_box=665,1923,805,1980 size=700x285
2026-12-02 08:51:37 UTC  CROP  P38 P38_c03.jpg scan_box=0,1179,297,1530 size=592x700 on=page.jpg
2026-12-02 08:51:38 UTC  CROP  P32 P32_c02.jpg scan_box=1450,1621,1605,1689 size=700x307
2026-12-02 08:52:49 UTC  READINGS  places=22 letters=43 seen_sha256=326344f4611204516f902c7b6fc7013233a7f778dc2564cb7377398d815f9f9c
2026-12-02 08:56:16 UTC  APPLY  places=22 changed=8 page_sha256=679cd8109d7920eb3796275426232f9a5b950e719e16ac26a6d6e44fb263beea answers_sha256=ba7e442c52334e1eb776ece59b97359191a8c61c7c76556fd19630eab05c8811 unknown_commands=0
2026-12-02 08:56:16 UTC  DONE  all conditions hold
2026-12-02 09:21:26 UTC  DONE  all conditions hold
```
