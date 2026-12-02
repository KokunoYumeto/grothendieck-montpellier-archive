# How the run worked: Q142s_04_142_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_04_142_026

Page: cote 142, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 15:41:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:35:49 UTC  PLACES  places=18 pictures=4 his=1 placed_by_map=20
2026-12-02 15:36:35 UTC  CROP  P24 P24_c01.jpg scan_box=876,301,1269,393 size=700x164
2026-12-02 15:36:35 UTC  CROP  P28 P28_c01.jpg scan_box=539,639,697,731 size=700x408
2026-12-02 15:36:35 UTC  CROP  P31 P31_c01.jpg scan_box=341,916,776,1084 size=700x270
2026-12-02 15:36:36 UTC  CROP  P33 P33_c01.jpg scan_box=1268,868,1364,943 size=700x547
2026-12-02 15:36:36 UTC  CROP  P40 P40_c01.jpg scan_box=1190,916,1302,992 size=700x475
2026-12-02 15:36:36 UTC  CROP  P41 P41_c01.jpg scan_box=1312,939,1407,1005 size=700x486
2026-12-02 15:36:36 UTC  CROP  P42 P42_c01.jpg scan_box=1428,932,1514,996 size=700x521
2026-12-02 15:36:36 UTC  CROP  P43 P43_c01.jpg scan_box=1596,921,1660,992 size=631x700
2026-12-02 15:36:37 UTC  CROP  P44 P44_c01.jpg scan_box=1310,880,1453,948 size=700x333
2026-12-02 15:36:37 UTC  CROP  P45 P45_c01.jpg scan_box=1504,851,1649,939 size=700x425
2026-12-02 15:36:37 UTC  CROP  P49 P49_c01.jpg scan_box=467,1386,707,1479 size=700x271
2026-12-02 15:36:37 UTC  CROP  P50 P50_c01.jpg scan_box=1465,1372,1661,1457 size=700x304
2026-12-02 15:36:37 UTC  CROP  P51 P51_c01.jpg scan_box=644,1518,862,1622 size=700x334
2026-12-02 15:36:37 UTC  CROP  P53 P53_c01.jpg scan_box=540,1771,716,1867 size=700x382 on=G04
2026-12-02 15:36:38 UTC  CROP  P55 P55_c01.jpg scan_box=929,2166,1610,2284 size=700x121
2026-12-02 15:36:38 UTC  CROP  P56 P56_c01.jpg scan_box=552,2256,1291,2346 size=700x85
2026-12-02 15:36:38 UTC  CROP  P57 P57_c01.jpg scan_box=39,947,247,1223 size=528x700
2026-12-02 15:36:38 UTC  CROP  P60 P60_c01.jpg scan_box=1494,2043,1654,2195 size=700x665
2026-12-02 15:37:27 UTC  CROP  P55 P55_c02.jpg scan_box=1365,2079,1594,2263 size=700x562
2026-12-02 15:37:27 UTC  CROP  P56 P56_c02.jpg scan_box=671,2262,830,2345 size=700x365
2026-12-02 15:38:15 UTC  READINGS  places=18 letters=20 seen_sha256=277a0f5310473a416a1e34688068552e379e8fdb1434a1327e07a61171d9ce30
2026-12-02 15:38:58 UTC  CROP  P56 P56_c03.jpg scan_box=1282,2253,1408,2336 size=700x461
2026-12-02 15:41:16 UTC  APPLY  places=18 changed=10 page_sha256=1adb7b2483ce73a8e0664713a80b5f116eab4e6439dd55d8c794c6050590e45f answers_sha256=ea5df4381d2e3f47efdc25214110d590be6d3c2755b06fed2551c7a24041449f unknown_commands=0
2026-12-02 15:41:16 UTC  DONE  all conditions hold
```
