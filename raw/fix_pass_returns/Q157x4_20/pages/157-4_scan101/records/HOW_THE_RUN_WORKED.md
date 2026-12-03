# How the run worked: Q157x4_20_157-4_101

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_20_157-4_101

Page: cote 157-4, scan 101. Written by tools/done.py from out/progress.log, 2026-12-03 16:28:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:04:46 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=25
2026-12-03 16:05:38 UTC  CROP  P01 P01_c01.jpg scan_box=230,126,1031,199 size=700x64
2026-12-03 16:05:39 UTC  CROP  P04 P04_c01.jpg scan_box=538,344,718,489 size=700x564
2026-12-03 16:05:40 UTC  CROP  P04 P04_c02.jpg scan_box=785,407,1272,522 size=700x165
2026-12-03 16:05:41 UTC  CROP  P05 P05_c01.jpg scan_box=237,550,365,646 size=700x525
2026-12-03 16:05:42 UTC  CROP  P11 P11_c01.jpg scan_box=1387,788,1650,876 size=700x234
2026-12-03 16:05:43 UTC  CROP  P12 P12_c01.jpg scan_box=268,1060,496,1290 size=694x700
2026-12-03 16:05:44 UTC  CROP  P14 P14_c01.jpg scan_box=404,1468,643,1592 size=700x363 on=G03
2026-12-03 16:05:45 UTC  CROP  P15 P15_c01.jpg scan_box=1440,1451,1654,1541 size=700x294
2026-12-03 16:05:46 UTC  CROP  P17 P17_c01.jpg scan_box=979,1734,1280,1829 size=700x221
2026-12-03 16:05:47 UTC  CROP  P17 P17_c02.jpg scan_box=1268,1640,1654,1756 size=700x210
2026-12-03 16:05:48 UTC  CROP  P18 P18_c01.jpg scan_box=1090,1805,1377,1863 size=700x141
2026-12-03 16:05:49 UTC  CROP  P20 P20_c01.jpg scan_box=548,1894,804,2043 size=700x407
2026-12-03 16:05:50 UTC  CROP  P23 P23_c01.jpg scan_box=319,2135,474,2242 size=700x483
2026-12-03 16:07:05 UTC  READINGS  places=11 letters=11 seen_sha256=b6b2adcc43bd5adc3d794161283d5e75ae7398039af356888f81ea0a90d1fd5f
2026-12-03 16:11:20 UTC  APPLY  places=11 changed=9 page_sha256=fd6497b08662e3bf7c4855517f68b55a8a1e15d2eeadf69c9484086ab445cb94 answers_sha256=584d57a74893114c0017d18541722ea269ec596db3f15349fe5a31144843244f unknown_commands=0
2026-12-03 16:11:20 UTC  DONE  all conditions hold
2026-12-03 16:28:15 UTC  DONE  all conditions hold
```
