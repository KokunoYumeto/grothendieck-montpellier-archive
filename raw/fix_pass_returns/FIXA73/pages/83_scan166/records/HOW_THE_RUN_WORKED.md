# How the run worked: FIXA73_83_166

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA73_83_166

Page: cote 83, scan 166. Written by tools/done.py from out/progress.log, 2026-12-01 11:35:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:01:22 UTC  PLACES  places=14 pictures=8 his=0 placed_by_map=0
2026-12-01 11:01:50 UTC  CROP  P01 P01_c01.jpg scan_box=311,194,482,305 size=700x454
2026-12-01 11:01:50 UTC  CROP  P01 P01_c02.jpg scan_box=510,205,729,298 size=700x297
2026-12-01 11:01:50 UTC  CROP  P02 P02_c01.jpg scan_box=981,205,1088,279 size=700x484
2026-12-01 11:01:50 UTC  CROP  P03 P03_c01.jpg scan_box=324,333,614,421 size=700x212
2026-12-01 11:01:50 UTC  CROP  P04 P04_c01.jpg scan_box=715,630,1035,708 size=700x171
2026-12-01 11:01:50 UTC  CROP  P04 P04_c02.jpg scan_box=1151,619,1456,699 size=700x184
2026-12-01 11:01:51 UTC  CROP  P05 P05_c01.jpg scan_box=686,879,1097,998 size=700x203 on=G04
2026-12-01 11:01:51 UTC  CROP  P05 P05_c02.jpg scan_box=1097,862,1632,999 size=700x179 on=G04
2026-12-01 11:02:04 UTC  CROP  P06 P06_c01.jpg scan_box=1128,997,1249,1082 size=700x492
2026-12-01 11:02:04 UTC  CROP  P07 P07_c01.jpg scan_box=769,1249,1083,1339 size=700x201
2026-12-01 11:02:04 UTC  CROP  P07 P07_c02.jpg scan_box=813,1329,1082,1429 size=700x260
2026-12-01 11:02:04 UTC  CROP  P07 P07_c03.jpg scan_box=793,1397,1228,1561 size=700x264 on=page
2026-12-01 11:02:04 UTC  CROP  P08 P08_c01.jpg scan_box=778,1593,939,1670 size=700x335 on=G07
2026-12-01 11:02:04 UTC  CROP  P09 P09_c01.jpg scan_box=635,1736,783,1790 size=700x255
2026-12-01 11:02:04 UTC  CROP  P10 P10_c01.jpg scan_box=1486,1652,1658,1792 size=700x570 on=page
2026-12-01 11:02:04 UTC  CROP  P11 P11_c01.jpg scan_box=695,1811,1098,1884 size=700x127
2026-12-01 11:02:19 UTC  CROP  P12 P12_c01.jpg scan_box=311,2154,485,2227 size=700x294
2026-12-01 11:02:19 UTC  CROP  P12 P12_c02.jpg scan_box=504,2112,649,2203 size=700x439
2026-12-01 11:02:19 UTC  CROP  P13 P13_c01.jpg scan_box=1355,2091,1524,2147 size=700x232
2026-12-01 11:02:19 UTC  CROP  P14 P14_c01.jpg scan_box=659,2217,885,2285 size=700x211
2026-12-01 11:02:19 UTC  CROP  P14 P14_c02.jpg scan_box=919,2197,1150,2276 size=700x239
2026-12-01 11:02:19 UTC  CROP  P04 P04_c03.jpg scan_box=716,658,769,707 size=700x647
2026-12-01 11:02:19 UTC  CROP  P09 P09_c02.jpg scan_box=636,1747,776,1775 size=700x140
2026-12-01 11:02:20 UTC  CROP  P01 P01_c03.jpg scan_box=368,216,447,310 size=588x700
2026-12-01 11:02:51 UTC  READINGS  places=14 letters=24 seen_sha256=41205e6ea2ab50a4abcc575d981c0d36b57d69679ec5a82dd5aa702ef0a2d096
2026-12-01 11:03:12 UTC  CROP  P03 P03_c02.jpg scan_box=324,331,492,436 size=700x438
2026-12-01 11:03:12 UTC  CROP  P05 P05_c03.jpg scan_box=264,1048,608,1137 size=700x181 on=G04
2026-12-01 11:03:12 UTC  CROP  P05 P05_c04.jpg scan_box=1384,862,1646,944 size=700x219 on=G04
2026-12-01 11:03:12 UTC  CROP  P04 P04_c04.jpg scan_box=1246,654,1326,695 size=700x359
2026-12-01 11:03:12 UTC  CROP  P07 P07_c04.jpg scan_box=819,1406,1100,1483 size=700x192 on=G06
2026-12-01 11:03:13 UTC  CROP  P07 P07_c05.jpg scan_box=819,1449,1037,1515 size=700x212 on=G06
2026-12-01 11:03:13 UTC  CROP  P12 P12_c03.jpg scan_box=407,2159,503,2229 size=700x510
2026-12-01 11:04:12 UTC  APPLY  places=14 changed=9 page_sha256=ab2b68286234a73525e218c15587e7e612af9ee9a9fbabfb92019a5619a49e98 answers_sha256=e38bd986f8d29e477aadb8bdd7a6286ce96c7acd736096cb94eb45d9e685b6f9 unknown_commands=0
2026-12-01 11:04:13 UTC  DONE  all conditions hold
2026-12-01 11:35:57 UTC  DONE  all conditions hold
```
