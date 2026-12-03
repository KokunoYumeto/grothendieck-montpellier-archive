# How the run worked: Q156x9_26_156-9_132

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_26_156-9_132

Page: cote 156-9, scan 132. Written by tools/done.py from out/progress.log, 2026-12-03 14:24:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 7 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 23 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:17:37 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=28
2026-12-03 14:19:01 UTC  CROP  P01 P01_c01.jpg scan_box=277,136,379,222 size=700x590
2026-12-03 14:19:01 UTC  CROP  P03 P03_c01.jpg scan_box=408,230,630,310 size=700x252
2026-12-03 14:19:01 UTC  CROP  P04 P04_c01.jpg scan_box=1260,227,1418,309 size=700x363
2026-12-03 14:19:01 UTC  CROP  P05 P05_c01.jpg scan_box=1430,232,1617,314 size=700x307
2026-12-03 14:19:02 UTC  CROP  P06 P06_c01.jpg scan_box=376,445,499,575 size=662x700
2026-12-03 14:19:02 UTC  CROP  P06 P06_c02.jpg scan_box=1189,442,1327,526 size=700x426
2026-12-03 14:19:02 UTC  CROP  P07 P07_c01.jpg scan_box=821,686,1206,786 size=700x182
2026-12-03 14:19:02 UTC  CROP  P08 P08_c01.jpg scan_box=310,768,697,903 size=700x244
2026-12-03 14:19:02 UTC  CROP  P09 P09_c01.jpg scan_box=797,727,1135,868 size=700x292
2026-12-03 14:19:02 UTC  CROP  P10 P10_c01.jpg scan_box=298,901,708,1017 size=700x198
2026-12-03 14:19:03 UTC  CROP  P12 P12_c01.jpg scan_box=943,951,1359,1035 size=700x141
2026-12-03 14:19:03 UTC  CROP  P13 P13_c01.jpg scan_box=298,1186,383,1283 size=613x700
2026-12-03 14:19:03 UTC  CROP  P14 P14_c01.jpg scan_box=417,1181,515,1277 size=700x686
2026-12-03 14:19:03 UTC  CROP  P15 P15_c01.jpg scan_box=566,1177,659,1274 size=671x700
2026-12-03 14:19:03 UTC  CROP  P16 P16_c01.jpg scan_box=780,1403,1037,1482 size=700x215
2026-12-03 14:19:03 UTC  CROP  P17 P17_c01.jpg scan_box=954,1491,1079,1613 size=700x683
2026-12-03 14:19:04 UTC  CROP  P18 P18_c01.jpg scan_box=284,1700,398,1802 size=700x626
2026-12-03 14:19:04 UTC  CROP  P19 P19_c01.jpg scan_box=448,1809,773,1913 size=700x224
2026-12-03 14:19:04 UTC  CROP  P21 P21_c01.jpg scan_box=685,2100,981,2174 size=700x175
2026-12-03 14:19:04 UTC  CROP  P22 P22_c01.jpg scan_box=1081,2063,1171,2136 size=700x568
2026-12-03 14:19:04 UTC  CROP  P23 P23_c01.jpg scan_box=1188,2041,1278,2135 size=670x700
2026-12-03 14:19:04 UTC  CROP  P24 P24_c01.jpg scan_box=418,2249,574,2341 size=700x413
2026-12-03 14:19:05 UTC  CROP  P25 P25_c01.jpg scan_box=907,2230,1057,2340 size=700x513
2026-12-03 14:19:05 UTC  CROP  P26 P26_c01.jpg scan_box=1269,2223,1449,2298 size=700x292
2026-12-03 14:19:05 UTC  CROP  P27 P27_c01.jpg scan_box=1251,2291,1304,2348 size=651x700
2026-12-03 14:19:05 UTC  CROP  P28 P28_c01.jpg scan_box=1313,2282,1644,2345 size=700x133
2026-12-03 14:19:05 UTC  CROP  P30 P30_c01.jpg scan_box=30,463,468,925 size=664x700
2026-12-03 14:21:05 UTC  READINGS  places=27 letters=48 seen_sha256=a17d6280fafc8d7ff3fec46654d5e366210c89455bd9b8d103ab3046bcdeccca
2026-12-03 14:22:34 UTC  CROP  P19 P19_c02.jpg scan_box=690,1814,785,1916 size=652x700
2026-12-03 14:22:34 UTC  CROP  P21 P21_c02.jpg scan_box=849,2072,984,2155 size=700x430
2026-12-03 14:24:58 UTC  APPLY  places=27 changed=13 page_sha256=a96abce5aec7da6f533b2e2ea3c8e4b57f5b28bd6d45c918d61c3ec73cd8b742 answers_sha256=69f8979c999f2236d22f83e389cb253f3054734d1d2ccceac41bf538637ea4c8 unknown_commands=0
2026-12-03 14:24:58 UTC  DONE  all conditions hold
```
