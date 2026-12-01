# How the run worked: N34_07_34_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_07_34_087

Page: cote 34, scan 87. Written by tools/done.py from out/progress.log, 2026-12-01 18:25:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 17:59:12 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=15
2026-12-01 18:00:00 UTC  CROP  P01 P01_c01.jpg scan_box=479,64,575,155 size=700x664
2026-12-01 18:00:01 UTC  CROP  P01 P01_c02.jpg scan_box=729,64,939,153 size=700x297
2026-12-01 18:00:01 UTC  CROP  P01 P01_c03.jpg scan_box=1029,65,1164,155 size=700x467
2026-12-01 18:00:01 UTC  CROP  P06 P06_c01.jpg scan_box=661,346,782,449 size=700x596
2026-12-01 18:00:01 UTC  CROP  P06 P06_c02.jpg scan_box=995,345,1125,449 size=700x560
2026-12-01 18:00:02 UTC  CROP  P06 P06_c03.jpg scan_box=1130,353,1350,458 size=700x334
2026-12-01 18:00:02 UTC  CROP  P08 P08_c01.jpg scan_box=1384,483,1662,566 size=700x209
2026-12-01 18:00:02 UTC  CROP  P09 P09_c01.jpg scan_box=478,552,601,647 size=700x541
2026-12-01 18:00:02 UTC  CROP  P12 P12_c01.jpg scan_box=1272,668,1355,736 size=700x573
2026-12-01 18:00:03 UTC  CROP  P13 P13_c01.jpg scan_box=612,767,702,849 size=700x638
2026-12-01 18:00:03 UTC  CROP  P13 P13_c02.jpg scan_box=803,766,1207,854 size=700x152
2026-12-01 18:00:03 UTC  CROP  P14 P14_c01.jpg scan_box=270,846,388,891 size=700x267
2026-12-01 18:00:03 UTC  CROP  P15 P15_c01.jpg scan_box=617,851,700,936 size=684x700
2026-12-01 18:00:04 UTC  CROP  P15 P15_c02.jpg scan_box=781,846,1031,944 size=700x274
2026-12-01 18:00:04 UTC  CROP  P19 P19_c01.jpg scan_box=1537,1183,1634,1267 size=700x606
2026-12-01 18:00:04 UTC  CROP  P25 P25_c01.jpg scan_box=1136,1657,1218,1732 size=700x640
2026-12-01 18:00:05 UTC  CROP  P26 P26_c01.jpg scan_box=1541,1657,1610,1726 size=700x700
2026-12-01 18:00:05 UTC  CROP  P27 P27_c01.jpg scan_box=670,1751,782,1821 size=700x438
2026-12-01 18:00:28 UTC  READINGS  places=12 letters=24 seen_sha256=61b603afd28458077ea41e0f2a850d7f5bcecbffc0bc061ae61de539218d3585
2026-12-01 18:01:31 UTC  APPLY  places=12 changed=4 page_sha256=13613df83ba471d06fbe4e2329bf3bef0178d4b35ad95612d80008909f264f4e answers_sha256=0e12c3cdbf0f9d03363391b5f07586c0d2288b5e6a1c509369deef6400df75fa unknown_commands=0
2026-12-01 18:01:32 UTC  DONE  all conditions hold
2026-12-01 18:25:50 UTC  DONE  all conditions hold
```
