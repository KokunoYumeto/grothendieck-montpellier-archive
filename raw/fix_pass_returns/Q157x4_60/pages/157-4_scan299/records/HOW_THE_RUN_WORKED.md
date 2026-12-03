# How the run worked: Q157x4_60_157-4_299

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_60_157-4_299

Page: cote 157-4, scan 299. Written by tools/done.py from out/progress.log, 2026-12-03 17:02:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:55:11 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=14
2026-12-03 16:56:25 UTC  CROP  P03 P03_c01.jpg scan_box=1041,235,1176,309 size=700x384
2026-12-03 16:56:26 UTC  CROP  P04 P04_c01.jpg scan_box=1296,231,1497,302 size=700x247
2026-12-03 16:56:26 UTC  CROP  P09 P09_c01.jpg scan_box=1248,772,1615,860 size=700x168
2026-12-03 16:56:26 UTC  CROP  P11 P11_c01.jpg scan_box=518,1766,879,1881 size=700x223
2026-12-03 16:56:26 UTC  CROP  P16 P16_c01.jpg scan_box=41,1856,449,2352 size=576x700 on=G04
2026-12-03 16:56:26 UTC  CROP  P16 P16_c02.jpg scan_box=370,1701,792,2298 size=495x700 on=G04
2026-12-03 16:58:04 UTC  CROP  P16 P16_c03.jpg scan_box=299,1993,592,2307 size=653x700 on=G04
2026-12-03 16:59:00 UTC  READINGS  places=5 letters=5 seen_sha256=59b0b3e6bb71dff7af1a73ed7ee75ccd79a34c82db127a7d19b653650ea7e00f
2026-12-03 17:00:51 UTC  CROP  X01 X01_c01.jpg scan_box=1252,2205,1446,2289 size=700x303 on=G04
2026-12-03 17:02:33 UTC  APPLY  places=5 changed=5 page_sha256=5802f520fbd9a983699b0196a19c0afb6a44ed87796a4108a03ba467c23e9639 answers_sha256=78d3f99f165b7e69ff8c50abaac72cd8f3b57d50271fa1d9e1c0e66cbd68644e unknown_commands=0
2026-12-03 17:02:34 UTC  DONE  all conditions hold
```
