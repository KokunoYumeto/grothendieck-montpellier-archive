# How the run worked: Q157x5_06_157-5_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_06_157-5_033

Page: cote 157-5, scan 33. Written by tools/done.py from out/progress.log, 2026-12-03 17:22:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:18:34 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=16
2026-12-03 17:19:15 UTC  CROP  P03 P03_c01.jpg scan_box=519,264,877,353 size=700x174
2026-12-03 17:19:15 UTC  CROP  P08 P08_c01.jpg scan_box=868,559,1030,663 size=700x449
2026-12-03 17:19:15 UTC  CROP  P09 P09_c01.jpg scan_box=1394,1258,1486,1338 size=700x609
2026-12-03 17:19:15 UTC  CROP  P10 P10_c01.jpg scan_box=1119,1453,1201,1607 size=373x700
2026-12-03 17:19:15 UTC  CROP  P11 P11_c01.jpg scan_box=638,1855,855,1945 size=700x290
2026-12-03 17:19:16 UTC  CROP  P12 P12_c01.jpg scan_box=1000,1819,1090,1880 size=700x474
2026-12-03 17:19:16 UTC  CROP  P13 P13_c01.jpg scan_box=294,2066,618,2178 size=700x242
2026-12-03 17:19:16 UTC  CROP  P14 P14_c01.jpg scan_box=796,2135,892,2209 size=700x540
2026-12-03 17:19:16 UTC  CROP  X01 X01_c01.jpg scan_box=1388,222,1618,319 size=700x295 on=G01
2026-12-03 17:19:55 UTC  READINGS  places=8 letters=8 seen_sha256=07ff0ac8ca3419014844543f0e019d0d6c1bf4b29d2e78215578fb3257251118
2026-12-03 17:20:21 UTC  CROP  P13 P13_c02.jpg scan_box=1177,1891,1545,1998 size=700x204
2026-12-03 17:20:21 UTC  CROP  P13 P13_c03.jpg scan_box=480,2061,613,2150 size=700x468
2026-12-03 17:22:28 UTC  APPLY  places=8 changed=6 page_sha256=47db823ed78664b21997e4e4cb29e51064c04dd620dfe278d9ab17a1932a86e3 answers_sha256=fdb0a58d56b9a0c5ed2002121833bb3f8db201ec479f12eb1d7c9d6df5aa6e0a unknown_commands=0
2026-12-03 17:22:28 UTC  DONE  all conditions hold
2026-12-03 17:22:57 UTC  DONE  all conditions hold
```
