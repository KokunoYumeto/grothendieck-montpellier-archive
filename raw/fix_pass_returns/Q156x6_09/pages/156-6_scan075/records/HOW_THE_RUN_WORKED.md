# How the run worked: Q156x6_09_156-6_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_09_156-6_075

Page: cote 156-6, scan 75. Written by tools/done.py from out/progress.log, 2026-12-03 14:17:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 3 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:13:08 UTC  PLACES  places=11 pictures=7 his=3 placed_by_map=15
2026-12-03 14:14:18 UTC  CROP  P01 P01_c01.jpg scan_box=362,93,799,181 size=700x141
2026-12-03 14:14:18 UTC  CROP  P02 P02_c01.jpg scan_box=703,404,850,493 size=700x424
2026-12-03 14:14:19 UTC  CROP  P07 P07_c01.jpg scan_box=182,804,273,884 size=700x615
2026-12-03 14:14:19 UTC  CROP  P09 P09_c01.jpg scan_box=916,783,1335,885 size=700x170
2026-12-03 14:14:19 UTC  CROP  P10 P10_c01.jpg scan_box=1327,903,1640,1089 size=700x416
2026-12-03 14:14:19 UTC  CROP  P10 P10_c02.jpg scan_box=818,900,1131,1021 size=700x271
2026-12-03 14:14:19 UTC  CROP  P11 P11_c01.jpg scan_box=182,1081,273,1151 size=700x538
2026-12-03 14:14:19 UTC  CROP  P12 P12_c01.jpg scan_box=638,1093,1021,1297 size=700x373
2026-12-03 14:14:20 UTC  CROP  P13 P13_c01.jpg scan_box=342,1343,586,1526 size=700x525 on=G03
2026-12-03 14:14:20 UTC  CROP  P14 P14_c01.jpg scan_box=231,1547,546,1619 size=700x160
2026-12-03 14:14:20 UTC  CROP  P15 P15_c01.jpg scan_box=582,1807,977,2073 size=700x471 on=M02
2026-12-03 14:14:20 UTC  CROP  P17 P17_c01.jpg scan_box=1068,1727,1555,1931 size=700x293 on=G05
2026-12-03 14:14:52 UTC  CROP  P02 P02_c02.jpg scan_box=554,219,639,308 size=669x700
2026-12-03 14:14:52 UTC  CROP  P15 P15_c02.jpg scan_box=864,1809,1203,2116 size=700x634 on=page.jpg
2026-12-03 14:15:33 UTC  READINGS  places=11 letters=22 seen_sha256=b27773e50a7ddcd375d138c438b47aa3314a21c3c61ccffb8f62a224070419d7
2026-12-03 14:17:11 UTC  APPLY  places=11 changed=8 page_sha256=4e791cd138ec92be5e832879ca3b3e630f7b01aa15c9ec645d1885d87ed02da2 answers_sha256=d4828dc3fe294f69ceada2e58e64a118a13c51e270df678d45fe935b35596831 unknown_commands=0
2026-12-03 14:17:11 UTC  DONE  all conditions hold
```
