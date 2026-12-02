# How the run worked: Q134x2_27_134-2_115

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_27_134-2_115

Page: cote 134-2, scan 115. Written by tools/done.py from out/progress.log, 2026-12-02 12:35:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:23:24 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=19
2026-12-02 12:24:56 UTC  CROP  P01 P01_c01.jpg scan_box=186,166,360,240 size=700x298
2026-12-02 12:24:56 UTC  CROP  P02 P02_c01.jpg scan_box=1155,192,1227,251 size=700x574
2026-12-02 12:24:56 UTC  CROP  P03 P03_c01.jpg scan_box=635,242,787,314 size=700x332
2026-12-02 12:24:57 UTC  CROP  P04 P04_c01.jpg scan_box=424,490,597,543 size=700x214
2026-12-02 12:24:57 UTC  CROP  P05 P05_c01.jpg scan_box=765,657,1108,737 size=700x163
2026-12-02 12:24:57 UTC  CROP  P06 P06_c01.jpg scan_box=1078,1309,1203,1368 size=700x330
2026-12-02 12:24:57 UTC  CROP  P07 P07_c01.jpg scan_box=932,1915,989,1971 size=700x688
2026-12-02 12:24:58 UTC  CROP  P08 P08_c01.jpg scan_box=1184,1915,1260,1961 size=700x424
2026-12-02 12:24:58 UTC  CROP  P09 P09_c01.jpg scan_box=719,1969,771,2025 size=650x700
2026-12-02 12:24:58 UTC  CROP  P10 P10_c01.jpg scan_box=941,1969,1009,2011 size=700x432
2026-12-02 12:24:58 UTC  CROP  P11 P11_c01.jpg scan_box=1341,1937,1608,2009 size=700x189
2026-12-02 12:24:58 UTC  CROP  P12 P12_c01.jpg scan_box=671,2023,738,2065 size=700x439
2026-12-02 12:24:59 UTC  CROP  P13 P13_c01.jpg scan_box=1360,2020,1418,2076 size=700x676
2026-12-02 12:24:59 UTC  CROP  P14 P14_c01.jpg scan_box=1224,2075,1374,2130 size=700x257
2026-12-02 12:24:59 UTC  CROP  P15 P15_c01.jpg scan_box=298,2129,365,2172 size=700x449
2026-12-02 12:24:59 UTC  CROP  P16 P16_c01.jpg scan_box=210,2180,346,2241 size=700x314
2026-12-02 12:25:00 UTC  CROP  P17 P17_c01.jpg scan_box=778,2181,832,2240 size=641x700
2026-12-02 12:25:00 UTC  CROP  P18 P18_c01.jpg scan_box=699,2238,821,2281 size=700x247
2026-12-02 12:25:00 UTC  CROP  P19 P19_c01.jpg scan_box=520,2329,781,2368 size=700x105
2026-12-02 12:25:00 UTC  CROP  P20 P20_c01.jpg scan_box=3,283,272,631 size=541x700
2026-12-02 12:26:26 UTC  READINGS  places=20 letters=39 seen_sha256=e3e634168615656e1fc16fc4618dadc32a2d963e601fd8d456a3e1aa89380220
2026-12-02 12:28:20 UTC  CROP  X01 X01_c01.jpg scan_box=1515,231,1663,299 size=700x322 on=page.jpg
2026-12-02 12:28:21 UTC  CROP  P20 P20_c02.jpg scan_box=23,559,92,623 size=700x649 on=page.jpg
2026-12-02 12:30:54 UTC  APPLY  places=20 changed=3 page_sha256=31e437b2c1fb7a5797e5d74788a5f4cab30736a0679da24784472d66d5f1b069 answers_sha256=c17d0bfdcbd8f8aac151d1c24bca73b8a6cf3176cb9fd0035e37968448dd2a1c unknown_commands=0
2026-12-02 12:30:54 UTC  DONE  all conditions hold
2026-12-02 12:35:50 UTC  DONE  all conditions hold
```
