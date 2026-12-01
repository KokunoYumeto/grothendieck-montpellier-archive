# How the run worked: FIXA97_78_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA97_78_083

Page: cote 78, scan 83. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:37:28 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=8
2026-12-01 15:38:04 UTC  CROP  P01 P01_c01.jpg scan_box=256,178,573,304 size=700x278
2026-12-01 15:38:05 UTC  CROP  P02 P02_c01.jpg scan_box=295,353,456,426 size=700x317
2026-12-01 15:38:05 UTC  CROP  P02 P02_c02.jpg scan_box=530,316,756,433 size=700x362
2026-12-01 15:38:06 UTC  CROP  P02 P02_c03.jpg scan_box=805,319,1014,432 size=700x378
2026-12-01 15:38:06 UTC  CROP  P02 P02_c04.jpg scan_box=1080,310,1437,448 size=700x271
2026-12-01 15:38:06 UTC  CROP  P03 P03_c01.jpg scan_box=283,554,454,650 size=700x393
2026-12-01 15:38:07 UTC  CROP  P03 P03_c02.jpg scan_box=519,545,794,650 size=700x267
2026-12-01 15:38:08 UTC  CROP  P04 P04_c01.jpg scan_box=254,875,349,944 size=700x508
2026-12-01 15:38:09 UTC  CROP  P04 P04_c02.jpg scan_box=416,791,1096,895 size=700x107
2026-12-01 15:38:10 UTC  CROP  P04 P04_c03.jpg scan_box=1184,778,1509,889 size=700x239
2026-12-01 15:38:10 UTC  CROP  P05 P05_c01.jpg scan_box=247,964,502,1147 size=700x502
2026-12-01 15:38:42 UTC  CROP  P06 P06_c01.jpg scan_box=305,1566,724,1746 size=700x301
2026-12-01 15:38:42 UTC  CROP  P06 P06_c02.jpg scan_box=297,1779,690,1987 size=700x370
2026-12-01 15:38:43 UTC  CROP  P06 P06_c03.jpg scan_box=770,1769,1104,1881 size=700x235
2026-12-01 15:38:43 UTC  CROP  P06 P06_c04.jpg scan_box=1113,1763,1531,1864 size=700x169
2026-12-01 15:38:44 UTC  CROP  P06 P06_c05.jpg scan_box=813,1885,1592,2001 size=700x104
2026-12-01 15:38:44 UTC  CROP  P07 P07_c01.jpg scan_box=464,2009,897,2105 size=700x155
2026-12-01 15:38:45 UTC  CROP  P07 P07_c02.jpg scan_box=579,2111,883,2195 size=700x193
2026-12-01 15:38:45 UTC  CROP  P07 P07_c03.jpg scan_box=597,2195,900,2278 size=700x192
2026-12-01 15:38:46 UTC  CROP  P08 P08_c01.jpg scan_box=311,2253,832,2345 size=700x124
2026-12-01 15:38:47 UTC  CROP  P08 P08_c02.jpg scan_box=839,2264,1372,2339 size=700x98
2026-12-01 15:38:48 UTC  CROP  P04 P04_c04.jpg scan_box=786,883,1078,990 size=700x257
2026-12-01 15:39:27 UTC  CROP  P06 P06_c06.jpg scan_box=1013,1765,1086,1857 size=555x700
2026-12-01 15:39:27 UTC  CROP  P08 P08_c03.jpg scan_box=1141,2275,1401,2336 size=700x164
2026-12-01 15:40:48 UTC  READINGS  places=8 letters=15 seen_sha256=f00ca315661be32ff39528eb3554e0f769ba3d0710650e8f211a3faa4c935643
2026-12-01 15:43:08 UTC  APPLY  places=8 changed=5 page_sha256=f29c4fafd8a2e02e9582ff71b66b805fef4aeadccf910759ce41c4d8f023e0d0 answers_sha256=33a8c6056d5af7ab95c7408b464b4fcb488879956356ebd8fd3c99b4c011cb35 unknown_commands=0
2026-12-01 15:43:23 UTC  DONE  all conditions hold
2026-12-01 15:43:51 UTC  DONE  all conditions hold
```
