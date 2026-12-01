# How the run worked: N34_12_34_144

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_12_34_144

Page: cote 34, scan 144. Written by tools/done.py from out/progress.log, 2026-12-01 18:10:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:48:22 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=23
2026-12-01 17:49:35 UTC  CROP  P01 P01_c01.jpg scan_box=349,19,565,80 size=700x198
2026-12-01 17:49:36 UTC  CROP  P05 P05_c01.jpg scan_box=282,135,362,199 size=700x560
2026-12-01 17:49:36 UTC  CROP  P08 P08_c01.jpg scan_box=487,238,655,314 size=700x317
2026-12-01 17:49:36 UTC  CROP  P08 P08_c02.jpg scan_box=748,233,925,326 size=700x368
2026-12-01 17:49:37 UTC  CROP  P08 P08_c03.jpg scan_box=985,231,1181,324 size=700x332
2026-12-01 17:49:37 UTC  CROP  P08 P08_c04.jpg scan_box=1415,225,1683,326 size=700x264
2026-12-01 17:49:37 UTC  CROP  P14 P14_c01.jpg scan_box=1197,556,1272,631 size=700x700
2026-12-01 17:49:38 UTC  CROP  P15 P15_c01.jpg scan_box=314,594,459,672 size=700x377
2026-12-01 17:49:38 UTC  CROP  P21 P21_c01.jpg scan_box=800,742,1050,825 size=700x232
2026-12-01 17:49:39 UTC  CROP  P25 P25_c01.jpg scan_box=801,1167,1047,1278 size=700x316
2026-12-01 17:49:39 UTC  CROP  P29 P29_c01.jpg scan_box=1549,1255,1607,1329 size=549x700
2026-12-01 17:49:40 UTC  CROP  P30 P30_c01.jpg scan_box=643,1380,718,1453 size=700x681
2026-12-01 17:49:40 UTC  CROP  P36 P36_c01.jpg scan_box=757,1818,997,1893 size=700x219
2026-12-01 17:49:41 UTC  CROP  P38 P38_c01.jpg scan_box=1207,1893,1320,1957 size=700x396
2026-12-01 17:49:42 UTC  CROP  P42 P42_c01.jpg scan_box=1137,1971,1221,2033 size=700x517
2026-12-01 17:50:21 UTC  CROP  P07 P07_c01.jpg scan_box=1131,129,1185,186 size=663x700
2026-12-01 17:50:42 UTC  READINGS  places=12 letters=24 seen_sha256=a6e2c47cfa607dd1a9bcb1f1b6803cfd272d506a59731b31c8b63b57390cddf2
2026-12-01 17:51:52 UTC  CROP  P08 P08_c05.jpg scan_box=868,233,961,320 size=700x655
2026-12-01 17:51:53 UTC  CROP  P21 P21_c02.jpg scan_box=768,700,1001,751 size=700x153
2026-12-01 17:51:53 UTC  CROP  P25 P25_c02.jpg scan_box=421,1172,543,1255 size=700x476
2026-12-01 17:53:30 UTC  APPLY  places=12 changed=4 page_sha256=0cb98e61e12cf98cda6d439d11fe835a30769c5fb6d21b83c8e2a0518fb59053 answers_sha256=77dbf9f312361642c5171b677cda99f870de555ab1a7f4520eb3a248f8ec9c1d unknown_commands=0
2026-12-01 17:53:31 UTC  DONE  all conditions hold
2026-12-01 18:10:08 UTC  DONE  all conditions hold
```
