# How the run worked: Q156x7_05_156-7_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_05_156-7_033

Page: cote 156-7, scan 33. Written by tools/done.py from out/progress.log, 2026-12-03 12:14:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:01:02 UTC  PLACES  places=21 pictures=4 his=1 placed_by_map=22
2026-12-03 12:02:07 UTC  CROP  P01 P01_c01.jpg scan_box=305,76,665,167 size=700x177
2026-12-03 12:02:07 UTC  CROP  P02 P02_c01.jpg scan_box=699,142,775,188 size=700x424
2026-12-03 12:02:07 UTC  CROP  P03 P03_c01.jpg scan_box=340,283,678,366 size=700x172
2026-12-03 12:02:08 UTC  CROP  P04 P04_c01.jpg scan_box=985,290,1165,362 size=700x280
2026-12-03 12:02:08 UTC  CROP  P05 P05_c01.jpg scan_box=556,369,717,442 size=700x317
2026-12-03 12:02:08 UTC  CROP  P05 P05_c02.jpg scan_box=830,361,984,455 size=700x427
2026-12-03 12:02:08 UTC  CROP  P06 P06_c01.jpg scan_box=531,761,1067,846 size=700x111
2026-12-03 12:02:08 UTC  CROP  P07 P07_c01.jpg scan_box=1304,761,1443,847 size=700x433
2026-12-03 12:02:08 UTC  CROP  P09 P09_c01.jpg scan_box=675,979,932,1046 size=700x182
2026-12-03 12:02:09 UTC  CROP  P10 P10_c01.jpg scan_box=1211,1012,1477,1094 size=700x216
2026-12-03 12:02:09 UTC  CROP  P12 P12_c01.jpg scan_box=1377,1329,1581,1419 size=700x309
2026-12-03 12:02:09 UTC  CROP  P13 P13_c01.jpg scan_box=321,1721,632,1833 size=700x252
2026-12-03 12:02:09 UTC  CROP  P14 P14_c01.jpg scan_box=687,1711,794,1785 size=700x484
2026-12-03 12:02:09 UTC  CROP  P15 P15_c01.jpg scan_box=586,1820,682,1881 size=700x445
2026-12-03 12:02:09 UTC  CROP  P16 P16_c01.jpg scan_box=885,1906,981,1961 size=700x401
2026-12-03 12:02:10 UTC  CROP  P17 P17_c01.jpg scan_box=1351,1845,1494,1934 size=700x436
2026-12-03 12:02:10 UTC  CROP  P17 P17_c02.jpg scan_box=1531,1886,1624,1970 size=700x632
2026-12-03 12:02:10 UTC  CROP  P18 P18_c01.jpg scan_box=358,2112,549,2177 size=700x238
2026-12-03 12:02:10 UTC  CROP  P19 P19_c01.jpg scan_box=79,2219,607,2284 size=700x86
2026-12-03 12:02:10 UTC  CROP  P20 P20_c01.jpg scan_box=360,2251,507,2330 size=700x376
2026-12-03 12:02:10 UTC  CROP  P21 P21_c01.jpg scan_box=949,2202,1209,2263 size=700x164
2026-12-03 12:02:11 UTC  CROP  P22 P22_c01.jpg scan_box=1083,2257,1295,2318 size=700x201
2026-12-03 12:02:11 UTC  CROP  P23 P23_c01.jpg scan_box=1375,2252,1523,2318 size=700x312
2026-12-03 12:03:30 UTC  READINGS  places=21 letters=40 seen_sha256=83b69df2a2401d5c70b9f65d54c4df6e5c6b4816d14dee4ac240f4f5363fdbba
2026-12-03 12:04:41 UTC  CROP  P21 P21_c02.jpg scan_box=1203,2192,1521,2282 size=700x198
2026-12-03 12:06:34 UTC  APPLY  places=21 changed=9 page_sha256=dacfaff631f26a63294c9820b774e0cd870f3a0435b216412851a32a14448ec2 answers_sha256=f972f7521e607390a8cd4772a2882fa3350d22ecae5dbc7658fb7461e274eb6d unknown_commands=0
2026-12-03 12:06:34 UTC  DONE  all conditions hold
2026-12-03 12:14:39 UTC  DONE  all conditions hold
```
