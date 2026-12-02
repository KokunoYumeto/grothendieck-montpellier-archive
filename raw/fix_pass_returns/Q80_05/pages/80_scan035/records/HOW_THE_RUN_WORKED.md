# How the run worked: Q80_05_80_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_05_80_035

Page: cote 80, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:13:04 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=13
2026-12-02 13:14:09 UTC  CROP  P01 P01_c01.jpg scan_box=573,119,954,213 size=700x173
2026-12-02 13:14:10 UTC  CROP  P02 P02_c01.jpg scan_box=1169,266,1321,350 size=700x387
2026-12-02 13:14:10 UTC  CROP  P03 P03_c01.jpg scan_box=243,382,447,448 size=700x226
2026-12-02 13:14:11 UTC  CROP  P04 P04_c01.jpg scan_box=1178,466,1444,710 size=700x642
2026-12-02 13:14:11 UTC  CROP  P04 P04_c02.jpg scan_box=938,660,1421,838 size=700x258
2026-12-02 13:14:12 UTC  CROP  P05 P05_c01.jpg scan_box=576,709,842,937 size=700x600
2026-12-02 13:14:12 UTC  CROP  P05 P05_c02.jpg scan_box=546,939,818,1124 size=700x476
2026-12-02 13:14:13 UTC  CROP  P05 P05_c03.jpg scan_box=847,938,1138,1069 size=700x315
2026-12-02 13:14:13 UTC  CROP  P06 P06_c01.jpg scan_box=539,1204,705,1322 size=700x498
2026-12-02 13:14:14 UTC  CROP  P06 P06_c02.jpg scan_box=1316,1245,1662,1493 size=700x502
2026-12-02 13:14:15 UTC  CROP  P07 P07_c01.jpg scan_box=376,1498,601,1591 size=700x289
2026-12-02 13:14:16 UTC  CROP  P08 P08_c01.jpg scan_box=1300,1507,1409,1575 size=700x437
2026-12-02 13:14:18 UTC  CROP  P10 P10_c01.jpg scan_box=1303,1671,1416,1794 size=643x700
2026-12-02 13:14:21 UTC  CROP  P11 P11_c01.jpg scan_box=980,1798,1203,1893 size=700x298
2026-12-02 13:14:21 UTC  CROP  P12 P12_c01.jpg scan_box=534,1953,732,2122 size=700x597
2026-12-02 13:14:22 UTC  CROP  P13 P13_c01.jpg scan_box=540,2169,824,2321 size=700x375
2026-12-02 13:14:22 UTC  CROP  P14 P14_c01.jpg scan_box=1161,94,1644,262 size=700x243 on=G01
2026-12-02 13:16:01 UTC  READINGS  places=13 letters=25 seen_sha256=28c4724cec6eeec5ce3c0c631425f054501358686ac55ca1f37eeca2f3c95a53
2026-12-02 13:17:16 UTC  CROP  P02 P02_c02.jpg scan_box=1301,276,1515,347 size=700x232
2026-12-02 13:17:16 UTC  CROP  P13 P13_c02.jpg scan_box=602,2161,664,2226 size=668x700
2026-12-02 13:19:41 UTC  APPLY  places=13 changed=3 page_sha256=18344111b47cf6a3f9fee8488833408489c326c1e0a10dd64b1a18c3123eece3 answers_sha256=f79863982c5441a26c82a736143af77e208af18a3372e452a44b32c3e4f9105a unknown_commands=0
2026-12-02 13:19:41 UTC  DONE  all conditions hold
2026-12-02 13:29:20 UTC  DONE  all conditions hold
```
