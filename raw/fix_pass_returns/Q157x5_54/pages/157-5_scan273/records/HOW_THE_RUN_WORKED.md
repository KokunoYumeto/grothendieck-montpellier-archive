# How the run worked: Q157x5_54_157-5_273

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_54_157-5_273

Page: cote 157-5, scan 273. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:16:36 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=9
2026-12-03 20:16:43 UTC  CROP  P01 P01_c01.jpg scan_box=1067,916,1420,1013 size=700x192
2026-12-03 20:16:43 UTC  CROP  P02 P02_c01.jpg scan_box=439,1310,850,1448 size=700x235
2026-12-03 20:16:43 UTC  CROP  P03 P03_c01.jpg scan_box=1085,1332,1584,1473 size=700x198
2026-12-03 20:16:43 UTC  CROP  P05 P05_c01.jpg scan_box=1040,1635,1534,1779 size=700x204
2026-12-03 20:16:43 UTC  CROP  P06 P06_c01.jpg scan_box=649,1790,965,1914 size=700x275
2026-12-03 20:16:43 UTC  CROP  P07 P07_c01.jpg scan_box=605,2153,785,2247 size=700x366
2026-12-03 20:16:43 UTC  CROP  P08 P08_c01.jpg scan_box=1311,2084,1659,2163 size=700x159
2026-12-03 20:16:43 UTC  CROP  P09 P09_c01.jpg scan_box=1515,2169,1666,2276 size=700x496
2026-12-03 20:16:44 UTC  CROP  P05 P05_c02.jpg scan_box=734,1924,1390,2070 size=700x156
2026-12-03 20:16:55 UTC  READINGS  places=7 letters=7 seen_sha256=b585b6f2d705352061b0df63f61edb724b35b58b878ff367fdae7a9833f9d3f5
2026-12-03 20:17:00 UTC  CROP  X01 X01_c01.jpg scan_box=295,1935,658,2041 size=700x204 on=G02
2026-12-03 20:17:21 UTC  APPLY  places=7 changed=5 page_sha256=b34c948223a75063dee3739062accc9795e8b1b82f650798401ef2c2f79fe0e7 answers_sha256=fbefaaf86b26736ea043071d7b38d39a0af3f598e0b6e27bb86a8b07740460e8 unknown_commands=0
2026-12-03 20:17:21 UTC  DONE  all conditions hold
2026-12-03 20:18:40 UTC  DONE  all conditions hold
```
