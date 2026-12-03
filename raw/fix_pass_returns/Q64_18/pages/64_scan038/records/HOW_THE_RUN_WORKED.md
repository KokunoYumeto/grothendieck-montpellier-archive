# How the run worked: Q64_18_64_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_18_64_038

Page: cote 64, scan 38. Written by tools/done.py from out/progress.log, 2026-12-03 17:06:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |
| kept, on a close-up | 8 |
| kept, without a close-up | 3 |

Changed without a close-up: P18 (none (G05 x0.82)).

## The log

```
2026-12-03 17:00:43 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=20
2026-12-03 17:01:53 UTC  CROP  P01 P01_c01.jpg scan_box=751,11,1298,288 size=700x354 on=page.jpg
2026-12-03 17:01:53 UTC  CROP  P01 P01_c02.jpg scan_box=687,456,889,557 size=700x350 on=G02
2026-12-03 17:01:53 UTC  CROP  P04 P04_c01.jpg scan_box=477,726,534,793 size=596x700
2026-12-03 17:01:54 UTC  CROP  P05 P05_c01.jpg scan_box=492,770,804,879 size=700x245
2026-12-03 17:01:54 UTC  CROP  P06 P06_c01.jpg scan_box=720,816,776,866 size=700x625
2026-12-03 17:01:54 UTC  CROP  P07 P07_c01.jpg scan_box=483,904,700,1006 size=700x329
2026-12-03 17:01:55 UTC  CROP  P07 P07_c02.jpg scan_box=759,895,1007,960 size=700x183
2026-12-03 17:01:55 UTC  CROP  P09 P09_c01.jpg scan_box=738,1326,1002,1410 size=700x223
2026-12-03 17:01:55 UTC  CROP  P10 P10_c01.jpg scan_box=1186,1289,1576,1381 size=700x165
2026-12-03 17:01:56 UTC  CROP  X01 X01_c01.jpg scan_box=709,1505,878,1592 size=700x360 on=G04
2026-12-03 17:01:56 UTC  CROP  P13 P13_c01.jpg scan_box=1368,1543,1530,1632 size=700x385
2026-12-03 17:01:56 UTC  CROP  P14 P14_c01.jpg scan_box=555,1761,995,1868 size=700x170
2026-12-03 17:01:57 UTC  CROP  P14 P14_c02.jpg scan_box=989,1728,1313,1837 size=700x235
2026-12-03 17:01:57 UTC  CROP  P17 P17_c01.jpg scan_box=1172,1964,1356,2079 size=700x438
2026-12-03 17:01:58 UTC  CROP  P20 P20_c01.jpg scan_box=300,2083,851,2256 size=700x220
2026-12-03 17:03:16 UTC  CROP  P01 P01_c03.jpg scan_box=836,354,978,476 size=700x601
2026-12-03 17:03:41 UTC  READINGS  places=14 letters=28 seen_sha256=920025720f9940c6047664586bce23549b83e0a534337e3395f7e0cc3feabeca
2026-12-03 17:04:39 UTC  CROP  X02 X02_c01.jpg scan_box=294,1988,387,2078 size=700x677 on=G05
2026-12-03 17:05:59 UTC  APPLY  places=14 changed=8 page_sha256=6612849b2d4a8f939d96b81c970f0555b78480aed34031b51fb8629bdeee91f4 answers_sha256=994f34fe86dc6184ccdad7a2bd07e51e612d8df49685ca63fc006530947d8665 unknown_commands=0
2026-12-03 17:06:00 UTC  DONE  all conditions hold
```
