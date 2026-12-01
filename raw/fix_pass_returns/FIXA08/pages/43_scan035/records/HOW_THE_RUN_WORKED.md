# How the run worked: FIXA08_43_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA08_43_035

Page: cote 43, scan 35. Written by tools/done.py from out/progress.log, 2026-12-01 11:23:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:03:38 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=0
2026-12-01 11:04:12 UTC  CROP  P01 P01_c01.jpg scan_box=210,71,528,187 size=700x255 on=page.jpg
2026-12-01 11:04:12 UTC  CROP  P02 P02_c01.jpg scan_box=423,230,749,355 size=700x268
2026-12-01 11:04:13 UTC  CROP  P02 P02_c02.jpg scan_box=847,258,1048,383 size=700x435
2026-12-01 11:04:13 UTC  CROP  P02 P02_c03.jpg scan_box=1047,251,1389,390 size=700x285
2026-12-01 11:04:14 UTC  CROP  P02 P02_c04.jpg scan_box=460,369,817,580 size=700x414 on=page.jpg
2026-12-01 11:04:14 UTC  CROP  P02 P02_c05.jpg scan_box=943,575,1507,763 size=700x233 on=page.jpg
2026-12-01 11:04:15 UTC  CROP  P03 P03_c01.jpg scan_box=638,856,957,942 size=700x189
2026-12-01 11:04:33 UTC  CROP  P04 P04_c01.jpg scan_box=1476,848,1652,929 size=700x322
2026-12-01 11:04:33 UTC  CROP  P05 P05_c01.jpg scan_box=720,920,881,1000 size=700x348
2026-12-01 11:04:34 UTC  CROP  P08 P08_c01.jpg scan_box=559,1013,868,1140 size=700x288
2026-12-01 11:04:34 UTC  CROP  P08 P08_c02.jpg scan_box=1146,1006,1520,1147 size=700x264
2026-12-01 11:04:35 UTC  CROP  P08 P08_c03.jpg scan_box=1190,1129,1553,1212 size=700x160
2026-12-01 11:04:35 UTC  CROP  P08 P08_c04.jpg scan_box=1547,1132,1724,1217 size=700x336
2026-12-01 11:04:36 UTC  CROP  P09 P09_c01.jpg scan_box=1036,1171,1237,1267 size=700x334
2026-12-01 11:04:50 UTC  CROP  P10 P10_c01.jpg scan_box=596,1244,937,1316 size=700x148
2026-12-01 11:04:50 UTC  CROP  P10 P10_c02.jpg scan_box=1148,1236,1610,1321 size=700x129
2026-12-01 11:04:51 UTC  CROP  P10 P10_c03.jpg scan_box=599,1316,973,1406 size=700x168
2026-12-01 11:04:51 UTC  CROP  P10 P10_c04.jpg scan_box=1147,1318,1636,1406 size=700x126
2026-12-01 11:04:52 UTC  CROP  P12 P12_c01.jpg scan_box=492,1580,921,1710 size=700x212
2026-12-01 11:04:52 UTC  CROP  P12 P12_c02.jpg scan_box=1098,1571,1448,1710 size=700x278
2026-12-01 11:04:53 UTC  CROP  P12 P12_c03.jpg scan_box=1421,1570,1708,1731 size=700x393
2026-12-01 11:05:02 UTC  CROP  P13 P13_c01.jpg scan_box=336,1746,888,1862 size=700x147
2026-12-01 11:05:02 UTC  CROP  P13 P13_c02.jpg scan_box=946,1739,1502,1832 size=700x117
2026-12-01 11:05:03 UTC  CROP  P15 P15_c01.jpg scan_box=674,1927,1043,2040 size=700x214
2026-12-01 11:05:03 UTC  CROP  P15 P15_c02.jpg scan_box=1030,1902,1503,2039 size=700x203
2026-12-01 11:05:04 UTC  CROP  P16 P16_c01.jpg scan_box=1447,774,1706,898 size=700x335 on=page.jpg
2026-12-01 11:05:04 UTC  CROP  P17 P17_c01.jpg scan_box=27,1890,488,2033 size=700x217 on=page.jpg
2026-12-01 11:05:05 UTC  CROP  P02 P02_c06.jpg scan_box=1051,417,1682,600 size=700x203 on=page.jpg
2026-12-01 11:05:39 UTC  READINGS  places=17 letters=34 seen_sha256=030c0fb362e07bd4ad3866510f9024a16110f316a22b106317febb4707e38104
2026-12-01 11:05:57 UTC  CROP  P03 P03_c02.jpg scan_box=834,844,968,935 size=700x475
2026-12-01 11:05:57 UTC  CROP  P08 P08_c05.jpg scan_box=1191,1128,1315,1197 size=700x390
2026-12-01 11:05:58 UTC  CROP  P08 P08_c06.jpg scan_box=1309,1125,1367,1190 size=625x700
2026-12-01 11:05:58 UTC  CROP  P14 P14_c01.jpg scan_box=442,1859,750,1938 size=700x180
2026-12-01 11:05:59 UTC  CROP  P02 P02_c07.jpg scan_box=1059,432,1206,604 size=598x700 on=page.jpg
2026-12-01 11:06:38 UTC  APPLY  places=17 changed=10 page_sha256=9612ac9424d50d16640eebd4ada8a03ebfd6a2f65b2847e0be8932e148c59e5a answers_sha256=037daa6c65cdaed1dd5681456f5d325332e8c12119ea8de6a9da721c8ae445b1 unknown_commands=0
2026-12-01 11:06:52 UTC  DONE  all conditions hold
2026-12-01 11:23:22 UTC  DONE  all conditions hold
```
