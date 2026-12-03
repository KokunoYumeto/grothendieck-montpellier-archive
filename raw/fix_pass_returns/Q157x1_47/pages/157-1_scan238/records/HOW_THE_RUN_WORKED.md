# How the run worked: Q157x1_47_157-1_238

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_47_157-1_238

Page: cote 157-1, scan 238. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:55:48 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=24
2026-12-03 15:57:12 UTC  CROP  P01 P01_c01.jpg scan_box=814,14,903,77 size=700x496
2026-12-03 15:57:13 UTC  CROP  P02 P02_c01.jpg scan_box=938,15,1013,82 size=700x625
2026-12-03 15:57:13 UTC  CROP  P03 P03_c01.jpg scan_box=936,151,1087,225 size=700x343
2026-12-03 15:57:14 UTC  CROP  P04 P04_c01.jpg scan_box=455,249,735,386 size=700x342
2026-12-03 15:57:14 UTC  CROP  P04 P04_c02.jpg scan_box=745,244,1133,391 size=700x265
2026-12-03 15:57:15 UTC  CROP  P07 P07_c01.jpg scan_box=818,768,1410,877 size=700x129
2026-12-03 15:57:15 UTC  CROP  P09 P09_c01.jpg scan_box=659,980,931,1054 size=700x190
2026-12-03 15:57:16 UTC  CROP  P10 P10_c01.jpg scan_box=1269,1015,1578,1131 size=700x263
2026-12-03 15:57:16 UTC  CROP  P11 P11_c01.jpg scan_box=1298,1118,1582,1219 size=700x249
2026-12-03 15:57:17 UTC  CROP  P14 P14_c01.jpg scan_box=1258,1529,1388,1634 size=700x565
2026-12-03 15:57:17 UTC  CROP  P18 P18_c01.jpg scan_box=605,1772,736,1855 size=700x444
2026-12-03 15:57:18 UTC  CROP  P22 P22_c01.jpg scan_box=546,2124,962,2244 size=700x202
2026-12-03 15:57:18 UTC  CROP  P23 P23_c01.jpg scan_box=966,2102,1331,2189 size=700x167
2026-12-03 15:57:19 UTC  CROP  P24 P24_c01.jpg scan_box=1102,2254,1396,2339 size=700x202
2026-12-03 15:59:18 UTC  CROP  P06 P06_c01.jpg scan_box=939,626,1157,747 size=700x389
2026-12-03 15:59:18 UTC  CROP  P04 P04_c03.jpg scan_box=910,248,1109,395 size=700x517
2026-12-03 15:59:54 UTC  READINGS  places=13 letters=13 seen_sha256=5dbd4c66bfca1a0111e743664f759e56abe1fb33d1bf93067fd6052812d7585e
2026-12-03 16:02:09 UTC  APPLY  places=13 changed=9 page_sha256=a83bd6515bc799f45dc32cc92a827d0b835e273cc5fee9a14eddf34b654b8561 answers_sha256=d3fcb47ab1844c773575860dd97131c70d4aaae82079c837301aa5421a5c8968 unknown_commands=0
2026-12-03 16:02:09 UTC  DONE  all conditions hold
```
