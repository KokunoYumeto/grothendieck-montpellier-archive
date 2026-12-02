# How the run worked: Q19_06_19_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_06_19_033

Page: cote 19, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 08:53:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 7 |
| SENSE | 1 |
| SKELETON | 14 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 29 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 20 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:35:20 UTC  PLACES  places=36 pictures=3 his=0 placed_by_map=35
2026-12-02 08:36:03 UTC  CROP  P02 P02_c01.jpg scan_box=385,77,439,124 size=700x609
2026-12-02 08:36:03 UTC  CROP  P03 P03_c01.jpg scan_box=931,66,1034,125 size=700x401
2026-12-02 08:36:03 UTC  CROP  P04 P04_c01.jpg scan_box=1128,73,1227,120 size=700x332
2026-12-02 08:36:14 UTC  CROP  P07 P07_c01.jpg scan_box=1114,127,1224,181 size=700x344
2026-12-02 08:36:15 UTC  CROP  P09 P09_c01.jpg scan_box=464,182,672,238 size=700x188
2026-12-02 08:36:15 UTC  CROP  P10 P10_c01.jpg scan_box=1236,178,1338,240 size=700x425
2026-12-02 08:36:16 UTC  CROP  P11 P11_c01.jpg scan_box=576,257,1014,308 size=700x82
2026-12-02 08:36:16 UTC  CROP  P12 P12_c01.jpg scan_box=379,332,710,398 size=700x140
2026-12-02 08:36:16 UTC  CROP  P13 P13_c01.jpg scan_box=241,418,374,492 size=700x389
2026-12-02 08:36:16 UTC  CROP  P15 P15_c01.jpg scan_box=448,419,571,480 size=700x347
2026-12-02 08:36:17 UTC  CROP  P17 P17_c01.jpg scan_box=935,476,1034,552 size=700x537
2026-12-02 08:36:17 UTC  CROP  P19 P19_c01.jpg scan_box=469,530,648,580 size=700x196
2026-12-02 08:36:17 UTC  CROP  P20 P20_c01.jpg scan_box=744,523,880,571 size=700x247
2026-12-02 08:36:18 UTC  CROP  P21 P21_c01.jpg scan_box=1011,516,1189,578 size=700x244
2026-12-02 08:36:18 UTC  CROP  P23 P23_c01.jpg scan_box=408,580,544,645 size=700x335
2026-12-02 08:36:18 UTC  CROP  P24 P24_c01.jpg scan_box=1432,530,1573,588 size=700x288
2026-12-02 08:36:19 UTC  CROP  P26 P26_c01.jpg scan_box=443,673,730,758 size=700x207
2026-12-02 08:36:19 UTC  CROP  P27 P27_c01.jpg scan_box=195,819,266,912 size=534x700
2026-12-02 08:36:19 UTC  CROP  P28 P28_c01.jpg scan_box=1175,693,1490,811 size=700x262
2026-12-02 08:36:19 UTC  CROP  P29 P29_c01.jpg scan_box=1270,750,1662,830 size=700x143
2026-12-02 08:36:19 UTC  CROP  P30 P30_c01.jpg scan_box=197,881,354,970 size=700x397
2026-12-02 08:36:20 UTC  CROP  P31 P31_c01.jpg scan_box=318,1012,654,1104 size=700x192
2026-12-02 08:36:20 UTC  CROP  P32 P32_c01.jpg scan_box=720,985,1121,1066 size=700x141
2026-12-02 08:36:20 UTC  CROP  P34 P34_c01.jpg scan_box=244,1139,596,1255 size=700x231 on=G03
2026-12-02 08:36:20 UTC  CROP  P35 P35_c01.jpg scan_box=406,1224,626,1570 size=445x700
2026-12-02 08:36:20 UTC  CROP  P36 P36_c01.jpg scan_box=1000,1076,1413,1488 size=700x698 on=page.jpg
2026-12-02 08:36:20 UTC  CROP  P37 P37_c01.jpg scan_box=653,1212,860,1304 size=700x311 on=G03
2026-12-02 08:37:29 UTC  CROP  P33 P33_c01.jpg scan_box=240,1118,920,1591 size=700x487 on=page.jpg
2026-12-02 08:37:29 UTC  CROP  P37 P37_c02.jpg scan_box=68,1877,229,1996 size=700x517 on=page.jpg
2026-12-02 08:37:29 UTC  CROP  P16 P16_c01.jpg scan_box=665,416,914,472 size=700x157
2026-12-02 08:37:29 UTC  CROP  P06 P06_c01.jpg scan_box=452,122,564,174 size=700x325
2026-12-02 08:37:30 UTC  CROP  P22 P22_c01.jpg scan_box=1508,496,1626,542 size=700x273
2026-12-02 08:38:15 UTC  READINGS  places=36 letters=71 seen_sha256=4020ea056d2d5ee8f51d65b4969051a4b92450f9e491a93549ef66e0d065214b
2026-12-02 08:39:52 UTC  CROP  P32 P32_c02.jpg scan_box=692,993,900,1072 size=700x266
2026-12-02 08:39:52 UTC  CROP  P19 P19_c02.jpg scan_box=452,524,664,591 size=700x221
2026-12-02 08:41:20 UTC  APPLY  places=36 changed=11 page_sha256=d44e7ea3b20e196eaa76c40433105cfbba38ac22b5a33420272c93a508c5503f answers_sha256=d402714061a77dfc39025af2b03670c8a4477bd62c770eb97e43ca22c6027f5a unknown_commands=0
2026-12-02 08:41:20 UTC  DONE  all conditions hold
2026-12-02 08:53:56 UTC  DONE  all conditions hold
```
