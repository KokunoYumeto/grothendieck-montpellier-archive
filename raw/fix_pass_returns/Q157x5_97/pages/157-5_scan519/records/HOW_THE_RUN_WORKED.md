# How the run worked: Q157x5_97_157-5_519

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_97_157-5_519

Page: cote 157-5, scan 519. Written by tools/done.py from out/progress.log, 2026-12-03 16:18:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:09:22 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=23
2026-12-03 16:10:29 UTC  CROP  P01 P01_c01.jpg scan_box=395,176,546,299 size=700x570
2026-12-03 16:10:29 UTC  CROP  P02 P02_c01.jpg scan_box=886,232,1140,340 size=700x298
2026-12-03 16:10:30 UTC  CROP  P03 P03_c01.jpg scan_box=587,373,830,446 size=700x210
2026-12-03 16:10:30 UTC  CROP  P05 P05_c01.jpg scan_box=580,569,739,669 size=700x440
2026-12-03 16:10:30 UTC  CROP  P09 P09_c01.jpg scan_box=1010,916,1262,1013 size=700x269
2026-12-03 16:10:30 UTC  CROP  P12 P12_c01.jpg scan_box=567,1125,796,1239 size=700x348
2026-12-03 16:10:31 UTC  CROP  P19 P19_c01.jpg scan_box=697,1525,931,1647 size=700x365
2026-12-03 16:10:31 UTC  CROP  P19 P19_c02.jpg scan_box=907,1476,1249,1615 size=700x285
2026-12-03 16:10:31 UTC  CROP  P19 P19_c03.jpg scan_box=1469,1438,1656,1552 size=700x427
2026-12-03 16:10:31 UTC  CROP  P22 P22_c01.jpg scan_box=455,2168,565,2247 size=700x503 on=G03
2026-12-03 16:10:31 UTC  CROP  X01 X01_c01.jpg scan_box=570,2209,755,2329 size=700x454 on=G03
2026-12-03 16:11:58 UTC  READINGS  places=7 letters=7 seen_sha256=fd7191e6d4af4cf159060a1d2333e41637679fab8376f9bbedf8802dad3bf085
2026-12-03 16:13:41 UTC  CROP  X02 X02_c01.jpg scan_box=1166,95,1341,159 size=700x256 on=G01
2026-12-03 16:17:57 UTC  APPLY  places=7 changed=8 page_sha256=e09df89d0e9356d414b5b7e1797aaaf53508c7e6f9f0067a12a8d5debfd423d5 answers_sha256=a40d560998746a214dcd54374e32f69d4ed8201aaa3ba4b377b3f7dc03657ad8 unknown_commands=0
2026-12-03 16:17:57 UTC  DONE  all conditions hold
2026-12-03 16:18:32 UTC  DONE  all conditions hold
```
