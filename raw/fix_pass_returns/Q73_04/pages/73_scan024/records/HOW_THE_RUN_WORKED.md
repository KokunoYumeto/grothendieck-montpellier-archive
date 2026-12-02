# How the run worked: Q73_04_73_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_04_73_024

Page: cote 73, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 8 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 19 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 14 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:14:35 UTC  PLACES  places=27 pictures=4 his=0 placed_by_map=28
2026-12-02 09:15:44 UTC  CROP  P01 P01_c01.jpg scan_box=385,69,672,160 size=700x222
2026-12-02 09:15:44 UTC  CROP  P02 P02_c01.jpg scan_box=167,352,998,460 size=700x91
2026-12-02 09:15:44 UTC  CROP  P03 P03_c01.jpg scan_box=291,451,388,516 size=700x469
2026-12-02 09:15:44 UTC  CROP  P03 P03_c02.jpg scan_box=814,347,1311,435 size=700x124
2026-12-02 09:15:44 UTC  CROP  P04 P04_c01.jpg scan_box=422,451,615,521 size=700x254
2026-12-02 09:15:44 UTC  CROP  P05 P05_c01.jpg scan_box=787,462,1022,523 size=700x182
2026-12-02 09:15:45 UTC  CROP  P06 P06_c01.jpg scan_box=747,506,952,577 size=700x242
2026-12-02 09:15:45 UTC  CROP  P08 P08_c01.jpg scan_box=969,544,1174,609 size=700x222
2026-12-02 09:15:45 UTC  CROP  P10 P10_c01.jpg scan_box=901,633,1157,701 size=700x186
2026-12-02 09:15:45 UTC  CROP  P12 P12_c01.jpg scan_box=737,900,1135,978 size=700x137
2026-12-02 09:15:45 UTC  CROP  P13 P13_c01.jpg scan_box=719,989,833,1048 size=700x362
2026-12-02 09:15:45 UTC  CROP  P15 P15_c01.jpg scan_box=1226,1055,1379,1129 size=700x339
2026-12-02 09:15:45 UTC  CROP  P16 P16_c01.jpg scan_box=1232,1123,1364,1181 size=700x308
2026-12-02 09:15:46 UTC  CROP  P17 P17_c01.jpg scan_box=189,931,546,1041 size=700x216
2026-12-02 09:15:46 UTC  CROP  P23 P23_c01.jpg scan_box=667,1188,911,1262 size=700x212
2026-12-02 09:15:46 UTC  CROP  P24 P24_c01.jpg scan_box=1091,1189,1420,1268 size=700x168
2026-12-02 09:15:46 UTC  CROP  P25 P25_c01.jpg scan_box=1513,1209,1659,1315 size=700x508
2026-12-02 09:15:46 UTC  CROP  P27 P27_c01.jpg scan_box=245,1414,391,1497 size=700x398
2026-12-02 09:15:46 UTC  CROP  P28 P28_c01.jpg scan_box=537,1430,971,1504 size=700x119
2026-12-02 09:15:47 UTC  CROP  P30 P30_c01.jpg scan_box=991,1626,1201,1701 size=700x250
2026-12-02 09:15:47 UTC  CROP  P31 P31_c01.jpg scan_box=930,1768,1268,1846 size=700x162
2026-12-02 09:15:47 UTC  CROP  P32 P32_c01.jpg scan_box=249,1925,530,1998 size=700x182
2026-12-02 09:15:47 UTC  CROP  P32 P32_c02.jpg scan_box=254,2076,636,2154 size=700x143
2026-12-02 09:15:47 UTC  CROP  P33 P33_c01.jpg scan_box=801,2070,1256,2157 size=700x134
2026-12-02 09:15:47 UTC  CROP  P33 P33_c02.jpg scan_box=1462,2083,1617,2222 size=700x628
2026-12-02 09:15:48 UTC  CROP  P34 P34_c01.jpg scan_box=1240,1860,1650,1972 size=700x191 on=G04
2026-12-02 09:17:21 UTC  CROP  P03 P03_c03.jpg scan_box=328,344,936,433 size=700x102
2026-12-02 09:17:22 UTC  CROP  P01 P01_c02.jpg scan_box=434,174,1203,318 size=700x131
2026-12-02 09:17:22 UTC  CROP  P33 P33_c03.jpg scan_box=243,2074,392,2145 size=700x334
2026-12-02 09:18:26 UTC  READINGS  places=27 letters=53 seen_sha256=4546501d94b64c2269148fc93833ffedb3c625c124db87718e427dd098ea34f2
2026-12-02 09:20:09 UTC  CROP  P32 P32_c03.jpg scan_box=739,1936,966,1995 size=700x182
2026-12-02 09:21:59 UTC  APPLY  places=27 changed=9 page_sha256=a369f6f8a82094d0c86b45b42629e002f74930016dae1a08bc75bcfeec7b0e3a answers_sha256=35e529fbb2d0c39709f78f78d6febf7e72874b114eccec34672c3bc193b0d7b9 unknown_commands=0
2026-12-02 09:21:59 UTC  DONE  all conditions hold
2026-12-02 09:34:22 UTC  DONE  all conditions hold
```
