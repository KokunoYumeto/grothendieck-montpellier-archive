# How the run worked: Q157x3_02_157-3_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_02_157-3_008

Page: cote 157-3, scan 8. Written by tools/done.py from out/progress.log, 2026-12-03 18:45:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:42:37 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=12
2026-12-03 18:43:17 UTC  CROP  P01 P01_c01.jpg scan_box=532,143,825,243 size=700x239
2026-12-03 18:43:18 UTC  CROP  P04 P04_c01.jpg scan_box=501,829,873,938 size=700x205
2026-12-03 18:43:18 UTC  CROP  P05 P05_c01.jpg scan_box=692,930,925,1034 size=700x312
2026-12-03 18:43:18 UTC  CROP  P05 P05_c02.jpg scan_box=930,926,1085,1023 size=700x438
2026-12-03 18:43:18 UTC  CROP  P06 P06_c01.jpg scan_box=457,1200,721,1387 size=700x496
2026-12-03 18:43:18 UTC  CROP  P06 P06_c02.jpg scan_box=694,1068,886,1309 size=558x700
2026-12-03 18:43:18 UTC  CROP  P06 P06_c03.jpg scan_box=986,1180,1185,1279 size=700x348
2026-12-03 18:43:19 UTC  CROP  P07 P07_c01.jpg scan_box=285,1367,484,1453 size=700x303
2026-12-03 18:43:19 UTC  CROP  P11 P11_c01.jpg scan_box=516,1688,1231,1795 size=700x105
2026-12-03 18:43:19 UTC  CROP  P12 P12_c01.jpg scan_box=638,1914,1225,2017 size=700x123
2026-12-03 18:43:58 UTC  CROP  P11 P11_c02.jpg scan_box=597,1775,1134,1883 size=700x141
2026-12-03 18:44:14 UTC  READINGS  places=7 letters=7 seen_sha256=044e1eea2f37d418ad2b167da82ab02a25ed2920bb9ad38ead3a3eb97a79d950
2026-12-03 18:45:11 UTC  APPLY  places=7 changed=7 page_sha256=e98c16a743ecb8cb35a6d53f5d80f72c9762c2dc2adc60ec6462e7296b50e306 answers_sha256=6aa9e18411d094859e734ab48212b11873760b8aad4e5bccf3a9ebe95d40ae7f unknown_commands=0
2026-12-03 18:45:11 UTC  DONE  all conditions hold
```
