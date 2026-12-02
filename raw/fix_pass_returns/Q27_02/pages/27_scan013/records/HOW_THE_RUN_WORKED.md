# How the run worked: Q27_02_27_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_02_27_013

Page: cote 27, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 9 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 16 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:05:35 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=29
2026-12-02 09:07:37 UTC  CROP  P02 P02_c01.jpg scan_box=1239,81,1309,135 size=700x540
2026-12-02 09:07:37 UTC  CROP  P03 P03_c01.jpg scan_box=506,219,755,311 size=700x259
2026-12-02 09:07:37 UTC  CROP  P04 P04_c01.jpg scan_box=744,213,850,314 size=700x667
2026-12-02 09:07:37 UTC  CROP  P05 P05_c01.jpg scan_box=375,455,551,531 size=700x302
2026-12-02 09:07:37 UTC  CROP  P06 P06_c01.jpg scan_box=702,567,1085,654 size=700x159
2026-12-02 09:07:38 UTC  CROP  P09 P09_c01.jpg scan_box=699,760,782,821 size=700x514
2026-12-02 09:07:38 UTC  CROP  P10 P10_c01.jpg scan_box=951,755,1240,825 size=700x170
2026-12-02 09:07:38 UTC  CROP  P12 P12_c01.jpg scan_box=379,958,654,1044 size=700x219
2026-12-02 09:07:38 UTC  CROP  P13 P13_c01.jpg scan_box=516,1110,755,1187 size=700x226
2026-12-02 09:07:38 UTC  CROP  P14 P14_c01.jpg scan_box=776,1203,1185,1276 size=700x125
2026-12-02 09:07:38 UTC  CROP  P15 P15_c01.jpg scan_box=1349,1291,1504,1360 size=700x312
2026-12-02 09:07:39 UTC  CROP  P16 P16_c01.jpg scan_box=286,1401,453,1478 size=700x323
2026-12-02 09:07:39 UTC  CROP  P17 P17_c01.jpg scan_box=750,1398,978,1480 size=700x252
2026-12-02 09:07:39 UTC  CROP  P19 P19_c01.jpg scan_box=597,1493,698,1557 size=700x444
2026-12-02 09:07:39 UTC  CROP  P20 P20_c01.jpg scan_box=686,1688,822,1760 size=700x371
2026-12-02 09:07:39 UTC  CROP  P21 P21_c01.jpg scan_box=1002,1693,1318,1762 size=700x153
2026-12-02 09:07:39 UTC  CROP  P22 P22_c01.jpg scan_box=1482,1689,1639,1762 size=700x325
2026-12-02 09:07:40 UTC  CROP  P23 P23_c01.jpg scan_box=885,1766,982,1811 size=700x325
2026-12-02 09:07:40 UTC  CROP  P24 P24_c01.jpg scan_box=1171,1793,1273,1858 size=700x446
2026-12-02 09:07:40 UTC  CROP  P26 P26_c01.jpg scan_box=437,1905,718,1966 size=700x152
2026-12-02 09:07:40 UTC  CROP  P27 P27_c01.jpg scan_box=353,1987,779,2062 size=700x123
2026-12-02 09:07:40 UTC  CROP  P28 P28_c01.jpg scan_box=797,1985,1022,2064 size=700x246
2026-12-02 09:07:40 UTC  CROP  P29 P29_c01.jpg scan_box=1027,1978,1389,2063 size=700x164
2026-12-02 09:07:41 UTC  CROP  P30 P30_c01.jpg scan_box=49,103,145,195 size=700x671
2026-12-02 09:07:41 UTC  CROP  P31 P31_c01.jpg scan_box=152,194,374,306 size=700x353
2026-12-02 09:09:41 UTC  READINGS  places=27 letters=52 seen_sha256=5b96a8a907828e4c03a4792e5d91a8c2360f640a77317369e0b612330dfc192c
2026-12-02 09:12:59 UTC  CROP  P12 P12_c02.jpg scan_box=453,975,519,1026 size=700x541
2026-12-02 09:16:23 UTC  APPLY  places=27 changed=10 page_sha256=f3a379874aa89a4a6d3f3589e0d73595f55fdae1d6c26dd99ccb6bb5fb725eec answers_sha256=3d3bcea60c8bec091ada2a6bb4865e2435028fcda8f0385fcfbc2ef368a419aa unknown_commands=0
2026-12-02 09:16:24 UTC  DONE  all conditions hold
2026-12-02 09:19:54 UTC  APPLY  places=27 changed=10 page_sha256=f3a379874aa89a4a6d3f3589e0d73595f55fdae1d6c26dd99ccb6bb5fb725eec answers_sha256=ffb278e1e1fad4be7172bb772ba30421a027751bb8904500188973c6b2b0d95a unknown_commands=0
2026-12-02 09:19:54 UTC  DONE  all conditions hold
2026-12-02 09:24:33 UTC  DONE  all conditions hold
```
