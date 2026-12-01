# How the run worked: P79_07_79_153

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_07_79_153

Page: cote 79, scan 153. Written by tools/done.py from out/progress.log, 2026-12-01 18:40:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:33:41 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=24
2026-12-01 18:35:28 UTC  CROP  P01 P01_c01.jpg scan_box=617,103,1000,178 size=700x137
2026-12-01 18:35:29 UTC  CROP  P03 P03_c01.jpg scan_box=1346,249,1646,335 size=700x201
2026-12-01 18:35:29 UTC  CROP  P04 P04_c01.jpg scan_box=862,350,1012,503 size=686x700
2026-12-01 18:35:29 UTC  CROP  P04 P04_c02.jpg scan_box=849,498,1221,578 size=700x151
2026-12-01 18:35:30 UTC  CROP  P05 P05_c01.jpg scan_box=1207,466,1659,654 size=700x291
2026-12-01 18:35:30 UTC  CROP  P06 P06_c01.jpg scan_box=718,619,801,689 size=700x590
2026-12-01 18:35:30 UTC  CROP  P07 P07_c01.jpg scan_box=905,628,1056,684 size=700x260
2026-12-01 18:35:31 UTC  CROP  P08 P08_c01.jpg scan_box=502,722,735,826 size=700x312
2026-12-01 18:35:31 UTC  CROP  P08 P08_c02.jpg scan_box=854,704,1176,788 size=700x183
2026-12-01 18:35:31 UTC  CROP  P09 P09_c01.jpg scan_box=1499,681,1663,758 size=700x329
2026-12-01 18:35:32 UTC  CROP  P11 P11_c01.jpg scan_box=988,926,1349,1036 size=700x213
2026-12-01 18:35:32 UTC  CROP  P11 P11_c02.jpg scan_box=829,932,915,1003 size=700x578
2026-12-01 18:35:33 UTC  CROP  P12 P12_c01.jpg scan_box=262,1133,571,1203 size=700x159
2026-12-01 18:35:34 UTC  CROP  P13 P13_c01.jpg scan_box=1151,1106,1577,1207 size=700x166
2026-12-01 18:35:35 UTC  CROP  P14 P14_c01.jpg scan_box=830,1179,1104,1279 size=700x255
2026-12-01 18:35:35 UTC  CROP  P14 P14_c02.jpg scan_box=847,1422,1125,1488 size=700x166
2026-12-01 18:35:36 UTC  CROP  P15 P15_c01.jpg scan_box=957,1564,1475,1692 size=700x173
2026-12-01 18:35:37 UTC  CROP  P17 P17_c01.jpg scan_box=643,1813,769,1906 size=700x517
2026-12-01 18:35:38 UTC  CROP  P18 P18_c01.jpg scan_box=1076,1760,1328,1857 size=700x269
2026-12-01 18:35:38 UTC  CROP  P20 P20_c01.jpg scan_box=1289,1831,1430,1903 size=700x357
2026-12-01 18:35:39 UTC  CROP  P22 P22_c01.jpg scan_box=520,2077,614,2128 size=700x380
2026-12-01 18:35:39 UTC  CROP  P24 P24_c01.jpg scan_box=755,2091,1025,2187 size=700x249
2026-12-01 18:36:27 UTC  CROP  P18 P18_c02.jpg scan_box=695,1846,1106,1949 size=700x175 on=G05
2026-12-01 18:37:18 UTC  READINGS  places=19 letters=38 seen_sha256=1ceae69e5c305ce9d4283ee7c511dac21dd404abd2d857fa14cf275cd6254556
2026-12-01 18:38:25 UTC  CROP  P24 P24_c02.jpg scan_box=718,2286,1026,2335 size=700x111
2026-12-01 18:38:25 UTC  CROP  P03 P03_c02.jpg scan_box=457,281,776,375 size=700x206
2026-12-01 18:40:08 UTC  APPLY  places=19 changed=6 page_sha256=33105788fb0f2a9f4bf14217727d289dd4ceb722e5c6ff1c4738265f6e124fd0 answers_sha256=bcbd26aceba7666fe05d8c69db43422e7cc6db01009ff5c2f979b1fd5627eb51 unknown_commands=0
2026-12-01 18:40:08 UTC  DONE  all conditions hold
```
