# How the run worked: Q156x4s_03_156-4_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_03_156-4_035

Page: cote 156-4, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 16:28:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 4 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:03:48 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=19
2026-12-02 16:04:59 UTC  CROP  P01 P01_c01.jpg scan_box=272,75,805,190 size=700x151
2026-12-02 16:05:00 UTC  CROP  P02 P02_c01.jpg scan_box=241,171,447,317 size=700x496
2026-12-02 16:05:00 UTC  CROP  P03 P03_c01.jpg scan_box=875,223,948,288 size=700x623
2026-12-02 16:05:00 UTC  CROP  P04 P04_c01.jpg scan_box=762,302,923,390 size=700x383
2026-12-02 16:05:00 UTC  CROP  P05 P05_c01.jpg scan_box=1409,403,1551,468 size=700x320
2026-12-02 16:05:00 UTC  CROP  P06 P06_c01.jpg scan_box=910,736,1646,854 size=700x112
2026-12-02 16:05:01 UTC  CROP  P07 P07_c01.jpg scan_box=563,907,1430,1012 size=700x85
2026-12-02 16:05:01 UTC  CROP  P09 P09_c01.jpg scan_box=1275,1083,1427,1143 size=700x276
2026-12-02 16:05:01 UTC  CROP  P10 P10_c01.jpg scan_box=734,1265,1207,1341 size=700x112
2026-12-02 16:05:01 UTC  CROP  P11 P11_c01.jpg scan_box=1217,1200,1610,1324 size=700x221
2026-12-02 16:05:01 UTC  CROP  P12 P12_c01.jpg scan_box=329,1557,468,1610 size=700x267
2026-12-02 16:05:02 UTC  CROP  P13 P13_c01.jpg scan_box=503,1491,1151,1605 size=700x123
2026-12-02 16:05:02 UTC  CROP  P17 P17_c01.jpg scan_box=597,2051,697,2123 size=700x504
2026-12-02 16:05:02 UTC  CROP  P18 P18_c01.jpg scan_box=872,2088,1017,2170 size=700x396
2026-12-02 16:05:02 UTC  CROP  P19 P19_c01.jpg scan_box=365,2185,693,2304 size=700x254
2026-12-02 16:22:08 UTC  CROP  X01 X01_c01.jpg scan_box=1190,316,1515,400 size=700x181 on=G01
2026-12-02 16:23:11 UTC  READINGS  places=15 letters=18 seen_sha256=bb4126bfc4e37d079cbcd68a98b7605c312198b2178fedc565b6d8d9fd5affb1
2026-12-02 16:26:57 UTC  APPLY  places=15 changed=11 page_sha256=d063902d5842e0428182c0659ca26e921dc46134b743628a0d1dde3d4bbff0be answers_sha256=800f6651e711bd3be8a1bf4338f26484ab3098ce60f320f6d39268f776915893 unknown_commands=0
2026-12-02 16:26:57 UTC  DONE  all conditions hold
2026-12-02 16:28:06 UTC  DONE  all conditions hold
```
