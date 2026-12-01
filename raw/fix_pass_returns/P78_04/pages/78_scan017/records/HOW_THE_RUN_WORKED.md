# How the run worked: P78_04_78_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_04_78_017

Page: cote 78, scan 17. Written by tools/done.py from out/progress.log, 2026-12-01 18:39:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 7 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:32:01 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=22
2026-12-01 18:33:01 UTC  CROP  P01 P01_c01.jpg scan_box=608,273,938,377 size=700x221
2026-12-01 18:33:01 UTC  CROP  P01 P01_c02.jpg scan_box=650,386,833,448 size=700x237
2026-12-01 18:33:01 UTC  CROP  P02 P02_c01.jpg scan_box=546,596,807,672 size=700x204
2026-12-01 18:33:02 UTC  CROP  P02 P02_c02.jpg scan_box=562,854,1114,940 size=700x109
2026-12-01 18:33:02 UTC  CROP  P03 P03_c01.jpg scan_box=588,935,1017,1038 size=700x168
2026-12-01 18:33:03 UTC  CROP  P04 P04_c01.jpg scan_box=1331,1008,1471,1107 size=700x495
2026-12-01 18:33:03 UTC  CROP  P05 P05_c01.jpg scan_box=673,1191,815,1294 size=700x508
2026-12-01 18:33:04 UTC  CROP  P06 P06_c01.jpg scan_box=1108,1173,1229,1263 size=700x521
2026-12-01 18:33:04 UTC  CROP  P07 P07_c01.jpg scan_box=336,1344,548,1444 size=700x330
2026-12-01 18:33:04 UTC  CROP  P08 P08_c01.jpg scan_box=831,1348,1174,1449 size=700x206
2026-12-01 18:33:05 UTC  CROP  P14 P14_c01.jpg scan_box=1101,1643,1620,1732 size=700x120
2026-12-01 18:33:05 UTC  CROP  P15 P15_c01.jpg scan_box=799,1718,1080,1805 size=700x217
2026-12-01 18:33:06 UTC  CROP  P18 P18_c01.jpg scan_box=1474,1875,1634,1965 size=700x394
2026-12-01 18:33:06 UTC  CROP  P19 P19_c01.jpg scan_box=478,2030,530,2118 size=414x700
2026-12-01 18:33:06 UTC  CROP  P20 P20_c01.jpg scan_box=1322,2025,1537,2108 size=700x270
2026-12-01 18:33:07 UTC  CROP  P21 P21_c01.jpg scan_box=671,2141,774,2209 size=700x462
2026-12-01 18:33:07 UTC  CROP  P22 P22_c01.jpg scan_box=469,2220,615,2304 size=700x403
2026-12-01 18:33:07 UTC  CROP  P23 P23_c01.jpg scan_box=15,1256,184,1787 size=223x700
2026-12-01 18:33:08 UTC  CROP  P23 P23_c02.jpg scan_box=15,1746,188,2166 size=288x700
2026-12-01 18:33:08 UTC  CROP  P24 P24_c01.jpg scan_box=23,753,527,1157 size=700x561
2026-12-01 18:33:08 UTC  CROP  P26 P26_c01.jpg scan_box=17,1085,218,1218 size=700x463
2026-12-01 18:33:09 UTC  CROP  P27 P27_c01.jpg scan_box=1302,418,1669,540 size=700x233 on=G01
2026-12-01 18:35:13 UTC  READINGS  places=19 letters=37 seen_sha256=e4e84bd39c2b5fea215344304438a3100532238564806b7ffef91025f796c5f7
2026-12-01 18:39:11 UTC  APPLY  places=19 changed=7 page_sha256=f75c47f487aab08bb54e20f2de052387876a0f4ef099b992cfdce765579d1d2b answers_sha256=cdfb0bdc2fc7b63ce552ea8a1ed3c572b5e23e6a9c1588f947986c2c295ef30d unknown_commands=0
2026-12-01 18:39:11 UTC  DONE  all conditions hold
```
