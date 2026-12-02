# How the run worked: Q128_06_128_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_06_128_028

Page: cote 128, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 11:57:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 21 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 28 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:37:24 UTC  PLACES  places=31 pictures=5 his=0 placed_by_map=37
2026-12-02 11:38:21 UTC  CROP  P01 P01_c01.jpg scan_box=273,42,352,110 size=700x603
2026-12-02 11:38:21 UTC  CROP  P02 P02_c01.jpg scan_box=339,47,531,116 size=700x252
2026-12-02 11:38:21 UTC  CROP  P03 P03_c01.jpg scan_box=553,16,982,120 size=700x170
2026-12-02 11:38:21 UTC  CROP  P04 P04_c01.jpg scan_box=446,156,541,213 size=700x420
2026-12-02 11:38:22 UTC  CROP  P06 P06_c01.jpg scan_box=541,202,670,311 size=700x591
2026-12-02 11:38:22 UTC  CROP  P08 P08_c01.jpg scan_box=1550,333,1663,400 size=700x415
2026-12-02 11:38:22 UTC  CROP  P09 P09_c01.jpg scan_box=546,418,950,469 size=700x88
2026-12-02 11:38:22 UTC  CROP  P10 P10_c01.jpg scan_box=620,451,961,518 size=700x138
2026-12-02 11:38:22 UTC  CROP  P11 P11_c01.jpg scan_box=1359,524,1592,573 size=700x147
2026-12-02 11:38:23 UTC  CROP  P12 P12_c01.jpg scan_box=324,598,767,660 size=700x98
2026-12-02 11:38:23 UTC  CROP  P13 P13_c01.jpg scan_box=1148,606,1242,653 size=700x350
2026-12-02 11:38:23 UTC  CROP  P14 P14_c01.jpg scan_box=1422,605,1469,654 size=671x700
2026-12-02 11:38:23 UTC  CROP  P15 P15_c01.jpg scan_box=311,704,437,793 size=700x494
2026-12-02 11:38:23 UTC  CROP  P16 P16_c01.jpg scan_box=465,706,567,768 size=700x425
2026-12-02 11:38:23 UTC  CROP  P17 P17_c01.jpg scan_box=705,693,803,773 size=700x571
2026-12-02 11:38:24 UTC  CROP  P18 P18_c01.jpg scan_box=493,801,679,868 size=700x252
2026-12-02 11:38:24 UTC  CROP  P19 P19_c01.jpg scan_box=963,790,1210,872 size=700x232
2026-12-02 11:38:24 UTC  CROP  P20 P20_c01.jpg scan_box=1256,796,1424,877 size=700x338
2026-12-02 11:38:24 UTC  CROP  P22 P22_c01.jpg scan_box=318,905,421,989 size=700x571
2026-12-02 11:38:24 UTC  CROP  P24 P24_c01.jpg scan_box=1123,978,1271,1051 size=700x345
2026-12-02 11:38:24 UTC  CROP  P25 P25_c01.jpg scan_box=555,1092,635,1165 size=700x639
2026-12-02 11:38:25 UTC  CROP  P26 P26_c01.jpg scan_box=840,1085,916,1145 size=700x553
2026-12-02 11:38:25 UTC  CROP  P28 P28_c01.jpg scan_box=1175,1482,1242,1537 size=700x575
2026-12-02 11:38:25 UTC  CROP  P30 P30_c01.jpg scan_box=678,1605,782,1663 size=700x390
2026-12-02 11:38:25 UTC  CROP  P31 P31_c01.jpg scan_box=471,1687,781,1754 size=700x151
2026-12-02 11:38:25 UTC  CROP  P32 P32_c01.jpg scan_box=958,1684,1033,1743 size=700x551
2026-12-02 11:38:25 UTC  CROP  P35 P35_c01.jpg scan_box=620,1960,905,2014 size=700x133
2026-12-02 11:38:25 UTC  CROP  P36 P36_c01.jpg scan_box=380,2040,459,2096 size=700x496
2026-12-02 11:38:26 UTC  CROP  P37 P37_c01.jpg scan_box=1458,2026,1568,2084 size=700x369
2026-12-02 11:39:52 UTC  READINGS  places=31 letters=62 seen_sha256=837ce9307b3c5846cfb0f25bd90c584bd0fc9f60ba7e166a581f3e7824474e7b
2026-12-02 11:41:02 UTC  CROP  P20 P20_c02.jpg scan_box=733,803,902,865 size=700x257
2026-12-02 11:41:02 UTC  CROP  P33 P33_c01.jpg scan_box=960,1857,1162,1925 size=700x236
2026-12-02 11:41:41 UTC  CROP  X01 X01_c01.jpg scan_box=580,1163,1253,1271 size=700x112 on=page.jpg
2026-12-02 11:42:57 UTC  APPLY  places=31 changed=2 page_sha256=49254f9b281df3d92a70f0ab967a0e25205d258c1f11fb2cd35af7dbff1f08a0 answers_sha256=ad045bd39ef492b2cf8db2f4d356ddba743d00f9b6b21d2021432f6f8bbc625a unknown_commands=0
2026-12-02 11:42:57 UTC  DONE  all conditions hold
2026-12-02 11:57:54 UTC  DONE  all conditions hold
```
