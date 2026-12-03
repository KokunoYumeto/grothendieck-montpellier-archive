# How the run worked: Q57_22_57_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_22_57_116

Page: cote 57, scan 116. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 1 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 9 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:42 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=34
2026-12-03 15:44:03 UTC  CROP  P01 P01_c01.jpg scan_box=1211,78,1579,172 size=700x179
2026-12-03 15:44:03 UTC  CROP  P02 P02_c01.jpg scan_box=729,138,1058,242 size=700x221
2026-12-03 15:44:03 UTC  CROP  P04 P04_c01.jpg scan_box=1340,166,1612,249 size=700x214
2026-12-03 15:44:03 UTC  CROP  P06 P06_c01.jpg scan_box=982,225,1642,329 size=700x110
2026-12-03 15:44:03 UTC  CROP  P07 P07_c01.jpg scan_box=803,363,920,498 size=607x700
2026-12-03 15:44:04 UTC  CROP  P10 P10_c01.jpg scan_box=623,551,999,663 size=700x209
2026-12-03 15:44:04 UTC  CROP  P11 P11_c01.jpg scan_box=258,698,650,783 size=700x152
2026-12-03 15:44:04 UTC  CROP  P12 P12_c01.jpg scan_box=656,748,751,839 size=700x671
2026-12-03 15:44:04 UTC  CROP  P12 P12_c02.jpg scan_box=779,746,896,860 size=700x682
2026-12-03 15:44:05 UTC  CROP  P12 P12_c03.jpg scan_box=1018,746,1133,847 size=700x615
2026-12-03 15:44:05 UTC  CROP  P15 P15_c01.jpg scan_box=702,1063,1043,1165 size=700x209
2026-12-03 15:44:05 UTC  CROP  P17 P17_c01.jpg scan_box=1407,1066,1463,1142 size=516x700
2026-12-03 15:44:05 UTC  CROP  P18 P18_c01.jpg scan_box=1462,1066,1610,1148 size=700x388
2026-12-03 15:44:06 UTC  CROP  P23 P23_c01.jpg scan_box=679,1366,1248,1495 size=700x159
2026-12-03 15:44:06 UTC  CROP  P25 P25_c01.jpg scan_box=932,1569,1094,1678 size=700x471
2026-12-03 15:44:06 UTC  CROP  P27 P27_c01.jpg scan_box=313,1723,437,1806 size=700x469
2026-12-03 15:44:06 UTC  CROP  P30 P30_c01.jpg scan_box=1045,1829,1249,1927 size=700x336
2026-12-03 15:44:07 UTC  CROP  P32 P32_c01.jpg scan_box=1140,1923,1595,2022 size=700x152
2026-12-03 15:44:07 UTC  CROP  P33 P33_c01.jpg scan_box=342,2036,898,2126 size=700x113
2026-12-03 15:44:07 UTC  CROP  P33 P33_c02.jpg scan_box=859,2004,1489,2127 size=700x137
2026-12-03 15:44:07 UTC  CROP  P36 P36_c01.jpg scan_box=1220,761,1647,965 size=700x334 on=G03
2026-12-03 15:47:03 UTC  READINGS  places=21 letters=41 seen_sha256=4fb5e19f283582fd34df8d261b60c33d7813738f46b945f2930f53cd5d6056a2
2026-12-03 15:50:21 UTC  CROP  P33 P33_c03.jpg scan_box=864,2044,1166,2121 size=700x178
2026-12-03 15:50:21 UTC  CROP  P33 P33_c04.jpg scan_box=1147,2041,1422,2119 size=700x199
2026-12-03 15:50:21 UTC  CROP  P36 P36_c02.jpg scan_box=1222,762,1490,868 size=700x277 on=G03
2026-12-03 15:50:22 UTC  CROP  X01 X01_c01.jpg scan_box=1518,551,1668,714 size=644x700 on=G02
2026-12-03 15:50:22 UTC  CROP  X02 X02_c01.jpg scan_box=315,1601,536,1700 size=700x314 on=G05
2026-12-03 15:50:22 UTC  CROP-REFUSED  X02 used=26 cap=25
2026-12-03 15:50:22 UTC  CROP  X03 X03_c01.jpg scan_box=143,654,262,736 size=700x482 on=G02
2026-12-03 15:57:04 UTC  APPLY  places=21 changed=12 page_sha256=59a3da6d087ca0068b03747183fa34c8a319af22ffa9635f899d7cc1a8573ecd answers_sha256=9b9afc80c76db919c1aeb86dc05bac16adf052c4e189e992ffcf7626204ae3d7 unknown_commands=0
2026-12-03 15:57:40 UTC  DONE  all conditions hold
2026-12-03 16:02:37 UTC  DONE  all conditions hold
```
