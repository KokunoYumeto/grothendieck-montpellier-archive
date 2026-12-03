# How the run worked: Q25_34_25_166

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_34_25_166

Page: cote 25, scan 166. Written by tools/done.py from out/progress.log, 2026-12-03 15:42:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 23 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 27 |

| decided by | places |
|---|---|
| INK | 10 |
| SKELETON | 10 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 1 |
| low | 24 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:23:34 UTC  PLACES  places=31 pictures=1 his=0 placed_by_map=0
2026-12-03 15:24:32 UTC  CROP  P01 P01_c01.jpg scan_box=161,63,694,281 size=700x286 on=page.jpg
2026-12-03 15:24:32 UTC  CROP  P02 P02_c01.jpg scan_box=732,208,1358,349 size=700x158 on=page.jpg
2026-12-03 15:24:32 UTC  CROP  P03 P03_c01.jpg scan_box=268,344,736,468 size=700x185 on=page.jpg
2026-12-03 15:24:33 UTC  CROP  P04 P04_c01.jpg scan_box=757,455,1273,574 size=700x161 on=page.jpg
2026-12-03 15:24:33 UTC  CROP  P06 P06_c01.jpg scan_box=200,604,745,745 size=700x181 on=page.jpg
2026-12-03 15:24:33 UTC  CROP  P11 P11_c01.jpg scan_box=757,829,1281,957 size=700x171 on=page.jpg
2026-12-03 15:24:33 UTC  CROP  P12 P12_c01.jpg scan_box=906,944,1396,1051 size=700x153 on=page.jpg
2026-12-03 15:24:34 UTC  CROP  P13 P13_c01.jpg scan_box=519,1004,1145,1192 size=700x210 on=page.jpg
2026-12-03 15:24:34 UTC  CROP  P19 P19_c01.jpg scan_box=425,1395,975,1523 size=700x163 on=page.jpg
2026-12-03 15:24:34 UTC  CROP  P22 P22_c01.jpg scan_box=966,1608,1452,1732 size=700x179 on=page.jpg
2026-12-03 15:24:34 UTC  CROP  P24 P24_c01.jpg scan_box=319,1723,877,1872 size=700x187 on=page.jpg
2026-12-03 15:24:35 UTC  CROP  P25 P25_c01.jpg scan_box=906,1804,1464,1923 size=700x149 on=page.jpg
2026-12-03 15:24:35 UTC  CROP  P26 P26_c01.jpg scan_box=583,1897,1205,2047 size=700x169 on=page.jpg
2026-12-03 15:24:35 UTC  CROP  P28 P28_c01.jpg scan_box=289,2042,856,2162 size=700x148 on=page.jpg
2026-12-03 15:24:35 UTC  CROP  P29 P29_c01.jpg scan_box=847,2144,1384,2277 size=700x173 on=page.jpg
2026-12-03 15:24:36 UTC  CROP  P31 P31_c01.jpg scan_box=234,2421,481,2540 size=700x337 on=page.jpg
2026-12-03 15:25:11 UTC  READINGS  places=31 letters=31 seen_sha256=c3d8690c35353487d769e2addbbacd68e84199151c85c3c9e9ac7ba136141014
2026-12-03 15:28:49 UTC  CROP  P03 P03_c02.jpg scan_box=157,187,822,434 size=700x260 on=page.jpg
2026-12-03 15:28:49 UTC  CROP  P04 P04_c02.jpg scan_box=153,408,792,732 size=700x355 on=page.jpg
2026-12-03 15:28:49 UTC  CROP  P07 P07_c01.jpg scan_box=681,438,1298,732 size=700x334 on=page.jpg
2026-12-03 15:28:49 UTC  CROP  P09 P09_c01.jpg scan_box=1060,476,1677,766 size=700x329 on=page.jpg
2026-12-03 15:28:50 UTC  CROP  P10 P10_c01.jpg scan_box=140,744,783,996 size=700x274 on=page.jpg
2026-12-03 15:28:50 UTC  CROP  P11 P11_c02.jpg scan_box=872,753,1473,911 size=700x184 on=page.jpg
2026-12-03 15:28:51 UTC  CROP  P12 P12_c02.jpg scan_box=153,897,596,1026 size=700x204 on=page.jpg
2026-12-03 15:28:51 UTC  CROP  P13 P13_c02.jpg scan_box=208,983,711,1336 size=700x491 on=page.jpg
2026-12-03 15:28:51 UTC  CROP  P13 P13_c03.jpg scan_box=932,974,1507,1340 size=700x446 on=page.jpg
2026-12-03 15:28:52 UTC  CROP  P14 P14_c01.jpg scan_box=127,1285,771,1557 size=700x296 on=page.jpg
2026-12-03 15:28:52 UTC  CROP  P15 P15_c01.jpg scan_box=736,1289,1371,1570 size=700x310 on=page.jpg
2026-12-03 15:31:32 UTC  CROP  P13 P13_c04.jpg scan_box=613,948,911,1115 size=700x392 on=page.jpg
2026-12-03 15:31:32 UTC  CROP  P13 P13_c05.jpg scan_box=613,1195,1005,1357 size=700x289 on=page.jpg
2026-12-03 15:31:32 UTC  CROP  P16 P16_c01.jpg scan_box=1085,1314,1686,1604 size=700x338 on=page.jpg
2026-12-03 15:31:32 UTC  CROP  P19 P19_c02.jpg scan_box=621,1536,1286,1723 size=700x197 on=page.jpg
2026-12-03 15:31:33 UTC  CROP  P22 P22_c02.jpg scan_box=136,1680,788,1881 size=700x216 on=page.jpg
2026-12-03 15:31:33 UTC  CROP  P24 P24_c02.jpg scan_box=353,1829,1005,1983 size=700x165 on=page.jpg
2026-12-03 15:31:33 UTC  CROP  P26 P26_c02.jpg scan_box=178,1966,847,2145 size=700x187 on=page.jpg
2026-12-03 15:31:33 UTC  CROP  P28 P28_c02.jpg scan_box=174,2080,834,2362 size=700x299 on=page.jpg
2026-12-03 15:31:34 UTC  CROP  P29 P29_c02.jpg scan_box=783,2055,1447,2340 size=700x300 on=page.jpg
2026-12-03 15:31:34 UTC  CROP  P31 P31_c02.jpg scan_box=89,1889,226,2166 size=346x700 on=page.jpg
2026-12-03 15:32:27 UTC  CROP  P11 P11_c03.jpg scan_box=1387,765,1707,872 size=700x234 on=page.jpg
2026-12-03 15:32:27 UTC  CROP  P07 P07_c02.jpg scan_box=472,634,771,728 size=700x220 on=page.jpg
2026-12-03 15:35:48 UTC  APPLY  places=31 changed=13 page_sha256=6c2301e9415c1c0bd3fec63518760c10ca2e406910b06e805907de78d894b2ee answers_sha256=0f46302d4a0b37b98ec1bede77d5e53cb3605171ad0fa93c7d5a13b4421d7a69 unknown_commands=0
2026-12-03 15:35:48 UTC  DONE  all conditions hold
2026-12-03 15:42:30 UTC  DONE  all conditions hold
```
