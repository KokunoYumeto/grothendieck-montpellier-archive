# How the run worked: Q34_01_34_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_01_34_074

Page: cote 34, scan 74. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 14 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 17 |
| low | 6 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 16 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:37:25 UTC  PLACES  places=31 pictures=7 his=0 placed_by_map=30
2026-12-02 08:38:51 UTC  CROP  P01 P01_c01.jpg scan_box=489,44,765,143 size=700x251
2026-12-02 08:38:51 UTC  CROP  P01 P01_c02.jpg scan_box=835,47,1140,135 size=700x202
2026-12-02 08:38:51 UTC  CROP  P02 P02_c01.jpg scan_box=315,146,688,234 size=700x165
2026-12-02 08:38:51 UTC  CROP  P03 P03_c01.jpg scan_box=648,186,1017,258 size=700x137
2026-12-02 08:38:51 UTC  CROP  P05 P05_c01.jpg scan_box=434,353,721,430 size=700x188
2026-12-02 08:38:51 UTC  CROP  P06 P06_c01.jpg scan_box=1499,375,1574,432 size=700x532
2026-12-02 08:38:52 UTC  CROP  P07 P07_c01.jpg scan_box=459,458,757,523 size=700x153
2026-12-02 08:38:52 UTC  CROP  P08 P08_c01.jpg scan_box=794,457,1333,525 size=700x88
2026-12-02 08:38:52 UTC  CROP  P09 P09_c01.jpg scan_box=1360,444,1548,514 size=700x261
2026-12-02 08:38:52 UTC  CROP  P10 P10_c01.jpg scan_box=439,530,513,597 size=700x634
2026-12-02 08:38:52 UTC  CROP  P12 P12_c01.jpg scan_box=992,552,1101,613 size=700x392
2026-12-02 08:38:53 UTC  CROP  P13 P13_c01.jpg scan_box=294,647,368,733 size=602x700
2026-12-02 08:38:53 UTC  CROP  P14 P14_c01.jpg scan_box=375,653,475,730 size=700x539
2026-12-02 08:38:53 UTC  CROP  P16 P16_c01.jpg scan_box=657,673,1141,751 size=700x113
2026-12-02 08:38:53 UTC  CROP  P16 P16_c02.jpg scan_box=1010,695,1451,781 size=700x137
2026-12-02 08:38:53 UTC  CROP  P17 P17_c01.jpg scan_box=654,869,1197,961 size=700x119
2026-12-02 08:38:54 UTC  CROP  P18 P18_c01.jpg scan_box=486,964,800,1046 size=700x183
2026-12-02 08:38:54 UTC  CROP  P20 P20_c01.jpg scan_box=795,1039,994,1103 size=700x225
2026-12-02 08:38:54 UTC  CROP  P21 P21_c01.jpg scan_box=315,1143,496,1235 size=700x356
2026-12-02 08:38:54 UTC  CROP  P22 P22_c01.jpg scan_box=950,1114,1031,1186 size=700x622
2026-12-02 08:38:54 UTC  CROP  P23 P23_c01.jpg scan_box=1390,1110,1618,1185 size=700x230
2026-12-02 08:38:55 UTC  CROP  P24 P24_c01.jpg scan_box=473,1222,556,1318 size=605x700
2026-12-02 08:38:55 UTC  CROP  P25 P25_c01.jpg scan_box=913,1170,1492,1249 size=700x96
2026-12-02 08:38:55 UTC  CROP  P25 P25_c02.jpg scan_box=575,1220,1541,1288 size=700x49
2026-12-02 08:38:55 UTC  CROP  P26 P26_c01.jpg scan_box=682,1277,763,1361 size=675x700
2026-12-02 08:38:55 UTC  CROP  P27 P27_c01.jpg scan_box=559,1400,719,1462 size=700x271
2026-12-02 08:38:56 UTC  CROP  P28 P28_c01.jpg scan_box=710,1519,1216,1633 size=700x158
2026-12-02 08:38:56 UTC  CROP  P30 P30_c01.jpg scan_box=1445,1707,1628,1778 size=700x272
2026-12-02 08:38:56 UTC  CROP  P30 P30_c02.jpg scan_box=757,1873,1177,1968 size=700x158
2026-12-02 08:38:56 UTC  CROP  P31 P31_c01.jpg scan_box=25,645,300,893 size=700x631 on=G03
2026-12-02 08:38:56 UTC  CROP  P32 P32_c01.jpg scan_box=30,881,327,1413 size=391x700 on=page.jpg
2026-12-02 08:38:57 UTC  CROP  P32 P32_c02.jpg scan_box=30,1393,338,1797 size=534x700 on=page.jpg
2026-12-02 08:38:57 UTC  CROP  P33 P33_c01.jpg scan_box=29,1847,324,2071 size=700x532 on=G07
2026-12-02 08:38:57 UTC  CROP  P33 P33_c02.jpg scan_box=40,2043,323,2129 size=700x213 on=G07
2026-12-02 08:40:34 UTC  READINGS  places=31 letters=59 seen_sha256=7d8666938a41e921d979daab1124c463c89e93df5c6f19fb1cfce91b10f6e530
2026-12-02 08:41:38 UTC  CROP  P30 P30_c03.jpg scan_box=576,1770,1209,1845 size=700x83
2026-12-02 08:41:38 UTC  CROP  P33 P33_c03.jpg scan_box=199,1856,481,1958 size=700x253 on=G07
2026-12-02 08:43:31 UTC  APPLY  places=31 changed=12 page_sha256=87ac0ce50dfe2118dede864dc845783c613b228b8fe2df3fa0d7eb40cca64023 answers_sha256=b187cc152d1bdfaf907e79113afaf8f1617a96661a2213a3e4a0855174d61913 unknown_commands=0
2026-12-02 08:43:31 UTC  DONE  all conditions hold
2026-12-02 09:01:02 UTC  DONE  all conditions hold
```
