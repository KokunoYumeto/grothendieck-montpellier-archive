# How the run worked: Q157x2_63_157-2_316

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_63_157-2_316

Page: cote 157-2, scan 316. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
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
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:44 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=31
2026-12-03 15:47:01 UTC  CROP  P02 P02_c01.jpg scan_box=661,207,786,302 size=700x532
2026-12-03 15:47:01 UTC  CROP  P03 P03_c01.jpg scan_box=695,304,867,383 size=700x322
2026-12-03 15:47:02 UTC  CROP  P04 P04_c01.jpg scan_box=1460,304,1616,395 size=700x408
2026-12-03 15:47:02 UTC  CROP  P06 P06_c01.jpg scan_box=267,517,626,604 size=700x170
2026-12-03 15:47:02 UTC  CROP  P08 P08_c01.jpg scan_box=335,900,779,1010 size=700x173
2026-12-03 15:47:03 UTC  CROP  P19 P19_c01.jpg scan_box=717,1675,834,1747 size=700x431
2026-12-03 15:47:03 UTC  CROP  P21 P21_c01.jpg scan_box=624,1884,773,1994 size=700x517
2026-12-03 15:47:03 UTC  CROP  P21 P21_c02.jpg scan_box=945,1854,1165,1964 size=700x350
2026-12-03 15:47:03 UTC  CROP  P22 P22_c01.jpg scan_box=244,2047,381,2170 size=700x628 on=G05
2026-12-03 15:47:04 UTC  CROP  P23 P23_c01.jpg scan_box=394,2073,557,2176 size=700x442 on=G05
2026-12-03 15:47:04 UTC  CROP  P26 P26_c01.jpg scan_box=1315,2047,1606,2122 size=700x180
2026-12-03 15:47:04 UTC  CROP  P26 P26_c02.jpg scan_box=255,2175,441,2244 size=700x260
2026-12-03 15:47:05 UTC  CROP  P28 P28_c01.jpg scan_box=395,2217,523,2275 size=700x317
2026-12-03 15:47:05 UTC  CROP  P31 P31_c01.jpg scan_box=1385,2234,1659,2320 size=700x220
2026-12-03 15:47:05 UTC  CROP  P32 P32_c01.jpg scan_box=1299,1834,1654,2094 size=700x513 on=G04
2026-12-03 15:48:52 UTC  READINGS  places=13 letters=13 seen_sha256=165bc8ba797f9e9ddebb07b283a8394163dbba0f31f358687945ad3d5dc05a4a
2026-12-03 15:50:22 UTC  CROP  P04 P04_c02.jpg scan_box=1358,283,1502,388 size=700x510
2026-12-03 15:50:22 UTC  CROP  P32 P32_c02.jpg scan_box=1431,1902,1649,1964 size=700x199 on=G04
2026-12-03 15:52:20 UTC  APPLY  places=13 changed=10 page_sha256=e9088609332efccc75e35cdb21f271208304215843f4148d7968d08225b169b6 answers_sha256=a13f8f87176b6e6923d5d029d50d52a82e040e970c5d1063e409071e31a0951e unknown_commands=0
2026-12-03 15:52:21 UTC  DONE  all conditions hold
2026-12-03 16:01:52 UTC  DONE  all conditions hold
```
