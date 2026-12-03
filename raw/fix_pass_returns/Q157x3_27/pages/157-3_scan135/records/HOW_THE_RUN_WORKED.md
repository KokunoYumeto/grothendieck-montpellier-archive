# How the run worked: Q157x3_27_157-3_135

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_27_157-3_135

Page: cote 157-3, scan 135. Written by tools/done.py from out/progress.log, 2026-12-03 18:25:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:20:14 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=25
2026-12-03 18:21:02 UTC  CROP  P04 P04_c01.jpg scan_box=281,604,376,703 size=672x700
2026-12-03 18:21:02 UTC  CROP  P11 P11_c01.jpg scan_box=305,1225,585,1404 size=700x448
2026-12-03 18:21:03 UTC  CROP  P18 P18_c01.jpg scan_box=1410,1669,1640,1749 size=700x243 on=G05
2026-12-03 18:21:03 UTC  CROP  P19 P19_c01.jpg scan_box=315,1881,717,1967 size=700x150 on=G05
2026-12-03 18:21:03 UTC  CROP  P23 P23_c01.jpg scan_box=918,2027,1259,2173 size=700x300
2026-12-03 18:21:03 UTC  CROP  P24 P24_c01.jpg scan_box=1463,2047,1655,2155 size=700x394
2026-12-03 18:21:03 UTC  CROP  P25 P25_c01.jpg scan_box=831,2223,1086,2326 size=700x283
2026-12-03 18:21:03 UTC  CROP  P25 P25_c02.jpg scan_box=351,2227,654,2338 size=700x256
2026-12-03 18:22:11 UTC  READINGS  places=7 letters=7 seen_sha256=106437c842aaec1b1376e771aeeaa6f25c271a6bf55453427c65ba7a9784a307
2026-12-03 18:24:17 UTC  CROP  X01 X01_c01.jpg scan_box=315,1372,428,1491 size=665x700 on=G03
2026-12-03 18:25:20 UTC  APPLY  places=7 changed=6 page_sha256=15726518975a0fe2130f35b804fe48857969dfc12e90dfdcb1aaed1709a33720 answers_sha256=b2f2c7480e674df5c508f36f9f154c2f9e78ba84a2d273bd7792a9f4eaeddf11 unknown_commands=0
2026-12-03 18:25:20 UTC  DONE  all conditions hold
```
