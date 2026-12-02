# How the run worked: Q106_02_106_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q106_02_106_010

Page: cote 106, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 12:08:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 2 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 13 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 22 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 15 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:23:54 UTC  PLACES  places=33 pictures=6 his=0 placed_by_map=44
2026-12-02 11:25:08 UTC  CROP  P01 P01_c01.jpg scan_box=1086,133,1342,218 size=700x232
2026-12-02 11:25:09 UTC  CROP  P02 P02_c01.jpg scan_box=762,227,1027,438 size=700x557
2026-12-02 11:25:09 UTC  CROP  P03 P03_c01.jpg scan_box=1576,326,1684,392 size=700x428
2026-12-02 11:25:09 UTC  CROP  P04 P04_c01.jpg scan_box=1881,304,1984,383 size=700x537
2026-12-02 11:25:09 UTC  CROP  P06 P06_c01.jpg scan_box=1178,487,1519,590 size=700x211
2026-12-02 11:25:09 UTC  CROP  P07 P07_c01.jpg scan_box=1033,600,1216,690 size=700x344
2026-12-02 11:25:10 UTC  CROP  P11 P11_c01.jpg scan_box=1863,956,2044,1036 size=700x309
2026-12-02 11:25:10 UTC  CROP  P12 P12_c01.jpg scan_box=1049,1054,1140,1140 size=700x662
2026-12-02 11:25:10 UTC  CROP  P13 P13_c01.jpg scan_box=1051,1044,1207,1161 size=700x525
2026-12-02 11:25:10 UTC  CROP  P14 P14_c01.jpg scan_box=335,676,738,1108 size=653x700
2026-12-02 11:25:10 UTC  CROP  P15 P15_c01.jpg scan_box=1373,1126,1633,1240 size=700x307
2026-12-02 11:25:11 UTC  CROP  P18 P18_c01.jpg scan_box=1265,1351,1383,1447 size=700x569
2026-12-02 11:25:11 UTC  CROP  P20 P20_c01.jpg scan_box=140,1431,363,1743 size=500x700 on=page.jpg
2026-12-02 11:25:11 UTC  CROP  P23 P23_c01.jpg scan_box=873,1825,1311,1940 size=700x184
2026-12-02 11:25:11 UTC  CROP  P24 P24_c01.jpg scan_box=806,1969,900,2052 size=700x618
2026-12-02 11:25:11 UTC  CROP  P25 P25_c01.jpg scan_box=1126,2035,1362,2146 size=700x329
2026-12-02 11:25:12 UTC  CROP  P27 P27_c01.jpg scan_box=1761,2191,2039,2320 size=700x325
2026-12-02 11:25:12 UTC  CROP  P34 P34_c01.jpg scan_box=299,2679,489,2781 size=700x376
2026-12-02 11:25:12 UTC  CROP  P36 P36_c01.jpg scan_box=1601,2598,2047,2704 size=700x166
2026-12-02 11:25:12 UTC  CROP  P40 P40_c01.jpg scan_box=1361,2801,1566,2882 size=700x277 on=G06
2026-12-02 11:25:12 UTC  CROP  P42 P42_c01.jpg scan_box=1197,2872,1321,2938 size=700x373
2026-12-02 11:25:12 UTC  CROP  P44 P44_c01.jpg scan_box=2017,2883,2118,2950 size=700x464
2026-12-02 11:25:13 UTC  CROP  P45 P45_c01.jpg scan_box=1823,102,2211,268 size=700x299 on=G01
2026-12-02 11:26:07 UTC  CROP  P20 P20_c02.jpg scan_box=293,1599,393,1719 size=583x700 on=G03
2026-12-02 11:26:07 UTC  CROP  P44 P44_c02.jpg scan_box=1923,2867,2083,2952 size=700x372
2026-12-02 11:26:08 UTC  CROP  P09 P09_c01.jpg scan_box=1162,863,1389,945 size=700x253
2026-12-02 11:26:08 UTC  CROP  P10 P10_c01.jpg scan_box=1980,850,2139,928 size=700x343
2026-12-02 11:26:08 UTC  CROP  P17 P17_c01.jpg scan_box=1555,1244,1633,1313 size=700x619
2026-12-02 11:26:08 UTC  CROP  P31 P31_c01.jpg scan_box=708,2541,826,2620 size=700x469
2026-12-02 11:27:32 UTC  READINGS  places=33 letters=65 seen_sha256=d61e05799f408bad7c0ade37dff3b0e371d6e5af61b803702e74350974e478ee
2026-12-02 11:29:01 UTC  CROP  P17 P17_c02.jpg scan_box=1650,1241,1733,1309 size=700x573
2026-12-02 11:29:01 UTC  CROP  P02 P02_c02.jpg scan_box=545,246,632,441 size=312x700
2026-12-02 11:29:01 UTC  CROP  P42 P42_c02.jpg scan_box=1188,2871,1438,2943 size=700x202
2026-12-02 11:31:48 UTC  APPLY  places=33 changed=12 page_sha256=ffb9f355b574d10eac89606e5359d1cecabc133fce00ce289f33422069b19b72 answers_sha256=48d53fbd83b1e4625a9ebe463f310b2213afc1d445f28490b037fe5e89ad00aa unknown_commands=0
2026-12-02 11:31:48 UTC  DONE  all conditions hold
2026-12-02 12:04:08 UTC  APPLY  places=33 changed=12 page_sha256=6a8ed1684b75487e69b0786dc7fb7b7215e2d509af961d0a46d232cb64c0c9b6 answers_sha256=1b6048cff598ccd84645cee3323cf893b135ed06b136ba7a50f91c8d92da7dc0 unknown_commands=0
2026-12-02 12:04:08 UTC  DONE  all conditions hold
2026-12-02 12:08:36 UTC  DONE  all conditions hold
```
