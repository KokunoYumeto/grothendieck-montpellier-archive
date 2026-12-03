# How the run worked: Q157x4_58_157-4_289

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_58_157-4_289

Page: cote 157-4, scan 289. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:59 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=12
2026-12-03 15:45:45 UTC  CROP  P04 P04_c01.jpg scan_box=247,277,411,377 size=700x427
2026-12-03 15:45:45 UTC  CROP  P05 P05_c01.jpg scan_box=503,292,646,377 size=700x416
2026-12-03 15:45:45 UTC  CROP  P07 P07_c01.jpg scan_box=516,627,660,684 size=700x277
2026-12-03 15:45:45 UTC  CROP  P08 P08_c01.jpg scan_box=1510,852,1654,949 size=700x472
2026-12-03 15:45:46 UTC  CROP  P09 P09_c01.jpg scan_box=453,1058,595,1132 size=700x365
2026-12-03 15:45:46 UTC  CROP  P10 P10_c01.jpg scan_box=957,980,1153,1085 size=700x375
2026-12-03 15:45:46 UTC  CROP  P11 P11_c01.jpg scan_box=1044,1351,1227,1466 size=700x440
2026-12-03 15:45:46 UTC  CROP  P12 P12_c01.jpg scan_box=378,1784,652,1880 size=700x245
2026-12-03 15:45:47 UTC  CROP  P12 P12_c02.jpg scan_box=1371,1671,1626,1759 size=700x242
2026-12-03 15:45:47 UTC  CROP  P12 P12_c03.jpg scan_box=995,1971,1245,2057 size=700x241
2026-12-03 15:45:47 UTC  CROP  P12 P12_c04.jpg scan_box=1515,1976,1669,2081 size=700x477
2026-12-03 15:45:47 UTC  CROP  P13 P13_c01.jpg scan_box=76,974,467,1293 size=700x571
2026-12-03 15:47:51 UTC  READINGS  places=9 letters=9 seen_sha256=8ad2332387e07e731ae3487bf5ce728f2e54d51f84e2dc84491405690b14ab55
2026-12-03 15:50:28 UTC  CROP  X01 X01_c01.jpg scan_box=388,1008,467,1065 size=700x505 on=G02
2026-12-03 15:53:18 UTC  APPLY  places=9 changed=9 page_sha256=67af70480e3ca2f5c4a6eb4e88180017e07116a16b37863f0582571ee8cb8865 answers_sha256=0e3327bc0b2ca29860aa4dbcdebabaffd32932e18d7259797ba2aabd5e9d0ac5 unknown_commands=0
2026-12-03 15:53:18 UTC  DONE  all conditions hold
```
