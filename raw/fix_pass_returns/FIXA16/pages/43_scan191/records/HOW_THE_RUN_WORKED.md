# How the run worked: FIXA16_43_191

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA16_43_191

Page: cote 43, scan 191. Written by tools/done.py from out/progress.log, 2026-12-01 11:33:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| PLAIN | 4 |
| SKELETON | 9 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 22 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:43:43 UTC  PLACES  places=32 pictures=5 his=0 placed_by_map=31
2026-12-01 10:43:56 UTC  CROP  P02 P02_c01.jpg scan_box=693,22,873,118 size=700x373
2026-12-01 10:43:56 UTC  CROP  P04 P04_c01.jpg scan_box=400,134,611,225 size=700x302
2026-12-01 10:43:56 UTC  CROP  P06 P06_c01.jpg scan_box=834,235,1008,295 size=700x241
2026-12-01 10:43:57 UTC  CROP  P07 P07_c01.jpg scan_box=278,312,443,394 size=700x348
2026-12-01 10:43:57 UTC  CROP  P08 P08_c01.jpg scan_box=1016,312,1183,398 size=700x360
2026-12-01 10:43:57 UTC  CROP  P10 P10_c01.jpg scan_box=583,438,677,493 size=700x410
2026-12-01 10:43:58 UTC  CROP  P13 P13_c01.jpg scan_box=597,641,870,693 size=700x133
2026-12-01 10:43:58 UTC  CROP  P16 P16_c01.jpg scan_box=310,888,400,982 size=670x700
2026-12-01 10:43:59 UTC  CROP  P17 P17_c01.jpg scan_box=771,893,904,970 size=700x405
2026-12-01 10:43:59 UTC  CROP  P20 P20_c01.jpg scan_box=1080,976,1301,1076 size=700x317
2026-12-01 10:43:59 UTC  CROP  P21 P21_c01.jpg scan_box=958,1165,1068,1244 size=700x503
2026-12-01 10:44:00 UTC  CROP  P22 P22_c01.jpg scan_box=659,1260,820,1326 size=700x287
2026-12-01 10:44:00 UTC  CROP  P24 P24_c01.jpg scan_box=1478,1355,1648,1435 size=700x329
2026-12-01 10:44:01 UTC  CROP  P26 P26_c01.jpg scan_box=625,1682,742,1742 size=700x359 on=G04
2026-12-01 10:44:01 UTC  CROP  P28 P28_c01.jpg scan_box=769,1746,965,1818 size=700x257
2026-12-01 10:44:01 UTC  CROP  P31 P31_c01.jpg scan_box=704,1917,1293,1987 size=700x83
2026-12-01 10:46:29 UTC  CROP  P32 P32_c01.jpg scan_box=30,1715,393,2120 size=627x700 on=page.jpg
2026-12-01 10:47:05 UTC  READINGS  places=32 letters=53 seen_sha256=f7fd246224d955678587fbaaa7e3c601c68363221118a12b6c9805545c50b402
2026-12-01 10:47:17 UTC  CROP  P03 P03_c01.jpg scan_box=1575,68,1664,151 size=700x653
2026-12-01 10:47:17 UTC  CROP  P05 P05_c01.jpg scan_box=930,144,1102,217 size=700x297
2026-12-01 10:47:18 UTC  CROP  P17 P17_c02.jpg scan_box=762,901,1140,982 size=700x150
2026-12-01 10:47:18 UTC  CROP  P28 P28_c02.jpg scan_box=854,1758,947,1807 size=700x369
2026-12-01 10:47:18 UTC  CROP  P31 P31_c02.jpg scan_box=962,1932,1302,1976 size=700x91
2026-12-01 10:47:19 UTC  CROP  P13 P13_c02.jpg scan_box=750,639,865,703 size=700x390
2026-12-01 10:48:16 UTC  APPLY  places=32 changed=10 page_sha256=3eb456dc63677c93ea9e18b7524d9756e99efe082346b2236461169cfd065be5 answers_sha256=1334f142001d4cb3330243e8921208799f8ff3e337aacee92eba4f81cd9a30f5 unknown_commands=0
2026-12-01 10:48:34 UTC  DONE  all conditions hold
2026-12-01 10:48:42 UTC  APPLY  places=32 changed=10 page_sha256=096de299b6f29b01358bcfb56e0d117eb149d93627b0e2b2a964febb0ae3e31b answers_sha256=2c542f597a3862a55c17b3d859c59409945bd6cd5642925ac3e77ab8068b968a unknown_commands=0
2026-12-01 10:48:42 UTC  DONE  all conditions hold
2026-12-01 11:33:58 UTC  DONE  all conditions hold
```
