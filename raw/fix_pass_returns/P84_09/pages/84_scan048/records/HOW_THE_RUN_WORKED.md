# How the run worked: P84_09_84_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_09_84_048

Page: cote 84, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 08:05:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| PLAIN | 2 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:43:42 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=35
2026-12-02 07:59:07 UTC  CROP  P02 P02_c01.jpg scan_box=542,148,799,216 size=700x185
2026-12-02 07:59:07 UTC  CROP  P02 P02_c02.jpg scan_box=1112,157,1194,240 size=692x700
2026-12-02 07:59:07 UTC  CROP  P02 P02_c03.jpg scan_box=943,215,1055,279 size=700x400
2026-12-02 07:59:08 UTC  CROP  P03 P03_c01.jpg scan_box=199,260,484,302 size=700x103
2026-12-02 07:59:08 UTC  CROP  P04 P04_c01.jpg scan_box=666,276,1035,392 size=700x220
2026-12-02 07:59:08 UTC  CROP  P05 P05_c01.jpg scan_box=560,413,829,533 size=700x312
2026-12-02 07:59:08 UTC  CROP  P05 P05_c02.jpg scan_box=560,539,997,611 size=700x115
2026-12-02 07:59:08 UTC  CROP  P06 P06_c01.jpg scan_box=351,639,412,705 size=647x700
2026-12-02 07:59:08 UTC  CROP  P09 P09_c01.jpg scan_box=647,800,1106,931 size=700x200
2026-12-02 07:59:08 UTC  CROP  P09 P09_c02.jpg scan_box=1101,752,1580,931 size=700x262
2026-12-02 07:59:09 UTC  CROP  P11 P11_c01.jpg scan_box=1066,927,1350,999 size=700x177
2026-12-02 07:59:09 UTC  CROP  P14 P14_c01.jpg scan_box=297,1253,406,1308 size=700x353
2026-12-02 07:59:09 UTC  CROP  P16 P16_c01.jpg scan_box=1163,1135,1632,1297 size=700x242
2026-12-02 07:59:09 UTC  CROP  P17 P17_c01.jpg scan_box=1329,1239,1613,1313 size=700x182 on=G04
2026-12-02 07:59:09 UTC  CROP  P18 P18_c01.jpg scan_box=201,1318,414,1362 size=700x145 on=G04
2026-12-02 07:59:09 UTC  CROP  P19 P19_c01.jpg scan_box=429,1322,876,1448 size=700x197
2026-12-02 07:59:09 UTC  CROP  P21 P21_c01.jpg scan_box=955,1409,1317,1521 size=700x217
2026-12-02 07:59:09 UTC  CROP  P23 P23_c01.jpg scan_box=666,1808,931,1899 size=700x240
2026-12-02 07:59:10 UTC  CROP  P24 P24_c01.jpg scan_box=186,1977,313,2055 size=700x430
2026-12-02 07:59:10 UTC  CROP  P26 P26_c01.jpg scan_box=470,2057,589,2131 size=700x435
2026-12-02 07:59:10 UTC  CROP  P27 P27_c01.jpg scan_box=937,2055,1033,2138 size=700x605
2026-12-02 07:59:10 UTC  CROP  P28 P28_c01.jpg scan_box=1043,2059,1121,2128 size=700x619
2026-12-02 07:59:10 UTC  CROP  P31 P31_c01.jpg scan_box=631,2149,843,2299 size=700x495
2026-12-02 07:59:10 UTC  CROP  P34 P34_c01.jpg scan_box=1068,2306,1172,2348 size=700x283
2026-12-02 08:01:02 UTC  CROP  P21 P21_c02.jpg scan_box=621,1438,898,1538 size=700x253
2026-12-02 08:01:02 UTC  CROP  P20 P20_c01.jpg scan_box=959,1336,1266,1399 size=700x144
2026-12-02 08:01:03 UTC  CROP  P29 P29_c01.jpg scan_box=1137,2052,1298,2131 size=700x343
2026-12-02 08:01:59 UTC  READINGS  places=22 letters=44 seen_sha256=5969a030e4655541e2a66e7af6b9b0418e5ed34a3b2066cc074760730780b4d0
2026-12-02 08:05:32 UTC  APPLY  places=22 changed=8 page_sha256=29245c5eea6881c76c6d9b44e0f0f0f01619c6ca3296a606d339672a33f6ce5e answers_sha256=f6234a08cc529c4593698a3094e6ccad2089593c4dfb32b22c206fc318a95312 unknown_commands=0
2026-12-02 08:05:33 UTC  DONE  all conditions hold
```
