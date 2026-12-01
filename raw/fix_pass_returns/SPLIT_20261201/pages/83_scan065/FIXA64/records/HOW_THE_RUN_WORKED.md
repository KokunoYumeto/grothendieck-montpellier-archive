# How the run worked: FIXA64_83_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA64_83_065

Page: cote 83, scan 65. Written by tools/done.py from out/progress.log, 2026-12-01 15:45:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 11:10:16 UTC  PLACES  places=25 pictures=4 his=0 placed_by_map=0
2026-12-01 15:05:55 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=17
2026-12-01 15:06:53 UTC  CROP  P02 P02_c01.jpg scan_box=1185,162,1262,233 size=700x645
2026-12-01 15:06:53 UTC  CROP  P05 P05_c01.jpg scan_box=954,480,1153,568 size=700x310
2026-12-01 15:06:53 UTC  CROP  P08 P08_c01.jpg scan_box=217,647,460,747 size=700x288
2026-12-01 15:06:53 UTC  CROP  P10 P10_c01.jpg scan_box=790,1064,952,1144 size=700x346
2026-12-01 15:06:53 UTC  CROP  P11 P11_c01.jpg scan_box=1132,1064,1234,1149 size=700x583
2026-12-01 15:06:53 UTC  CROP  P12 P12_c01.jpg scan_box=590,1157,655,1232 size=607x700
2026-12-01 15:06:54 UTC  CROP  P12 P12_c02.jpg scan_box=810,1142,966,1244 size=700x458
2026-12-01 15:06:54 UTC  CROP  P17 P17_c01.jpg scan_box=640,1403,987,1486 size=700x167
2026-12-01 15:06:54 UTC  CROP  P18 P18_c01.jpg scan_box=623,1499,999,1624 size=700x233
2026-12-01 15:06:54 UTC  CROP  P18 P18_c02.jpg scan_box=1205,1470,1651,1589 size=700x187
2026-12-01 15:06:54 UTC  CROP  P21 P21_c01.jpg scan_box=1400,1648,1608,1738 size=700x303
2026-12-01 15:06:54 UTC  CROP  P22 P22_c01.jpg scan_box=521,1856,642,1972 size=700x671
2026-12-01 15:06:54 UTC  CROP  P22 P22_c02.jpg scan_box=676,1836,1225,1953 size=700x149
2026-12-01 15:06:54 UTC  CROP  P23 P23_c01.jpg scan_box=997,1930,1103,2016 size=700x568
2026-12-01 15:06:54 UTC  CROP  P24 P24_c01.jpg scan_box=196,2087,350,2166 size=700x359
2026-12-01 15:06:54 UTC  CROP  P25 P25_c01.jpg scan_box=657,2139,984,2248 size=700x233
2026-12-01 15:07:24 UTC  READINGS  places=17 letters=27 seen_sha256=d10ac40e6e2e484e52733e24b7d13622fc46077d2f7d9193829506a73cd3bcc7
2026-12-01 15:07:51 UTC  CROP  P03 P03_c01.jpg scan_box=1321,385,1557,459 size=700x219
2026-12-01 15:07:51 UTC  CROP  P09 P09_c01.jpg scan_box=550,727,778,789 size=700x190
2026-12-01 15:07:51 UTC  CROP  P13 P13_c01.jpg scan_box=1156,1133,1465,1217 size=700x190
2026-12-01 15:07:51 UTC  CROP  P18 P18_c03.jpg scan_box=1216,1466,1365,1588 size=700x573
2026-12-01 15:07:51 UTC  CROP  P25 P25_c02.jpg scan_box=710,2138,895,2240 size=700x386
2026-12-01 15:07:51 UTC  CROP  P02 P02_c02.jpg scan_box=291,82,493,150 size=700x236 on=G01
2026-12-01 15:09:11 UTC  APPLY  places=17 changed=9 page_sha256=dade636f41db70e8630bf6fdf89852813176370ab735e89fdece334e092eb2c6 answers_sha256=06f6b39885da15f4b12697d1f0a1aadcbee1c4452b21f2ebb86d8a0409e21acf unknown_commands=0
2026-12-01 15:09:13 UTC  DONE  all conditions hold
2026-12-01 15:43:09 UTC  DONE  all conditions hold
2026-12-01 15:45:31 UTC  DONE  all conditions hold
```
