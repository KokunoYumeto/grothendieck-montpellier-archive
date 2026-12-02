# How the run worked: Q9_17_9_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_17_9_025

Page: cote 9, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 13:08:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:55:02 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=29
2026-12-02 12:56:45 UTC  CROP  P03 P03_c01.jpg scan_box=1019,205,1134,270 size=700x396
2026-12-02 12:56:45 UTC  CROP  P04 P04_c01.jpg scan_box=1327,186,1546,263 size=700x246
2026-12-02 12:56:46 UTC  CROP  P06 P06_c01.jpg scan_box=565,284,698,381 size=700x511
2026-12-02 12:56:46 UTC  CROP  P08 P08_c01.jpg scan_box=181,416,506,597 size=700x390
2026-12-02 12:56:46 UTC  CROP  P08 P08_c02.jpg scan_box=861,408,1145,510 size=700x251
2026-12-02 12:56:46 UTC  CROP  P09 P09_c01.jpg scan_box=511,627,686,710 size=700x332
2026-12-02 12:56:47 UTC  CROP  P12 P12_c01.jpg scan_box=213,739,497,858 size=700x293
2026-12-02 12:56:47 UTC  CROP  P12 P12_c02.jpg scan_box=547,741,852,851 size=700x252
2026-12-02 12:56:47 UTC  CROP  P12 P12_c03.jpg scan_box=208,846,656,1006 size=700x250
2026-12-02 12:56:48 UTC  CROP  P13 P13_c01.jpg scan_box=518,1008,652,1075 size=700x350
2026-12-02 12:56:48 UTC  CROP  P14 P14_c01.jpg scan_box=1150,965,1267,1035 size=700x419
2026-12-02 12:56:48 UTC  CROP  P15 P15_c01.jpg scan_box=224,1136,380,1217 size=700x363
2026-12-02 12:56:48 UTC  CROP  P16 P16_c01.jpg scan_box=735,1105,1136,1183 size=700x136
2026-12-02 12:56:48 UTC  CROP  P16 P16_c02.jpg scan_box=1122,1081,1295,1241 size=700x647
2026-12-02 12:56:49 UTC  CROP  P17 P17_c01.jpg scan_box=908,1267,1248,1388 size=700x249
2026-12-02 12:56:49 UTC  CROP  P19 P19_c01.jpg scan_box=1191,1376,1406,1464 size=700x287
2026-12-02 12:56:49 UTC  CROP  P21 P21_c01.jpg scan_box=782,1676,998,1789 size=700x366
2026-12-02 12:56:49 UTC  CROP  P23 P23_c01.jpg scan_box=866,1751,1220,1846 size=700x188
2026-12-02 12:56:50 UTC  CROP  P24 P24_c01.jpg scan_box=1306,1769,1500,1842 size=700x263 on=G04
2026-12-02 12:56:50 UTC  CROP  P25 P25_c01.jpg scan_box=481,1845,706,1916 size=700x221
2026-12-02 12:56:50 UTC  CROP  P29 P29_c01.jpg scan_box=694,2024,984,2111 size=700x210
2026-12-02 12:59:30 UTC  READINGS  places=17 letters=33 seen_sha256=809057231b66499ff047080853450b43a068a6c14edf4e4dabdbd6cec1699bb2
2026-12-02 13:02:06 UTC  CROP  P11 P11_c01.jpg scan_box=1047,620,1352,711 size=700x209 on=G01
2026-12-02 13:02:07 UTC  CROP  P12 P12_c04.jpg scan_box=306,917,372,967 size=700x530
2026-12-02 13:02:07 UTC  CROP  P16 P16_c03.jpg scan_box=741,1125,821,1188 size=700x551
2026-12-02 13:06:10 UTC  APPLY  places=17 changed=10 page_sha256=45a4d8d8ba942488eb06478e0d0eda1ab0dd82a096bb7524b87601d88e06b1da answers_sha256=9300cc18241126bff720f840dd0d256661b8a2774fb55415898016de15f4d855 unknown_commands=0
2026-12-02 13:06:10 UTC  DONE  all conditions hold
2026-12-02 13:08:35 UTC  DONE  all conditions hold
```
