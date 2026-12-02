# How the run worked: P84_02_84_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_02_84_011

Page: cote 84, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 08:29:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:43:46 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=15
2026-12-02 08:03:32 UTC  CROP  P01 P01_c01.jpg scan_box=897,250,1148,343 size=700x259
2026-12-02 08:03:32 UTC  CROP  P02 P02_c01.jpg scan_box=1164,271,1222,348 size=527x700
2026-12-02 08:03:33 UTC  CROP  P03 P03_c01.jpg scan_box=542,487,608,553 size=700x700
2026-12-02 08:03:33 UTC  CROP  P04 P04_c01.jpg scan_box=561,674,759,816 size=700x502
2026-12-02 08:03:33 UTC  CROP  P06 P06_c01.jpg scan_box=1292,947,1640,1055 size=700x217
2026-12-02 08:03:33 UTC  CROP  P10 P10_c01.jpg scan_box=1216,1880,1673,2038 size=700x242
2026-12-02 08:03:33 UTC  CROP  P11 P11_c01.jpg scan_box=180,2037,795,2139 size=700x116
2026-12-02 08:03:33 UTC  CROP  P11 P11_c02.jpg scan_box=783,2023,1393,2113 size=700x103
2026-12-02 08:03:34 UTC  CROP  P12 P12_c01.jpg scan_box=179,2109,681,2192 size=700x116
2026-12-02 08:03:34 UTC  CROP  P13 P13_c01.jpg scan_box=856,2146,1079,2239 size=700x292
2026-12-02 08:03:34 UTC  CROP  P15 P15_c01.jpg scan_box=380,2227,837,2337 size=700x168
2026-12-02 08:03:34 UTC  CROP  P15 P15_c02.jpg scan_box=825,2209,1267,2326 size=700x185
2026-12-02 08:03:34 UTC  CROP  P15 P15_c03.jpg scan_box=1259,2206,1661,2340 size=700x233
2026-12-02 08:04:48 UTC  READINGS  places=9 letters=17 seen_sha256=4878680cae001495e25fe8ee8bf708aba3915e7237896f66a5f6e09baffa384e
2026-12-02 08:05:23 UTC  CROP  P15 P15_c04.jpg scan_box=204,2212,637,2330 size=700x191
2026-12-02 08:06:19 UTC  APPLY  places=9 changed=4 page_sha256=77bb190b9d9f6a15debcdf58919707a4e43a8283bb4d2fc356e782f332df7c8c answers_sha256=131083ddb906b2f1d4a23f20817f9f721fc07d4312c2954c8c128aaa42699013 unknown_commands=0
2026-12-02 08:06:19 UTC  DONE  all conditions hold
2026-12-02 08:29:04 UTC  DONE  all conditions hold
```
