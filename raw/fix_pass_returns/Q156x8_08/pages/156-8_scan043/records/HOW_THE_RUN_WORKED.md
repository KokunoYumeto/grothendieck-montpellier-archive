# How the run worked: Q156x8_08_156-8_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_08_156-8_043

Page: cote 156-8, scan 43. Written by tools/done.py from out/progress.log, 2026-12-03 12:48:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 8 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:42:14 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=27
2026-12-03 12:43:37 UTC  CROP  P01 P01_c01.jpg scan_box=506,131,739,204 size=700x219
2026-12-03 12:43:37 UTC  CROP  P03 P03_c01.jpg scan_box=776,294,1173,370 size=700x134
2026-12-03 12:43:37 UTC  CROP  P04 P04_c01.jpg scan_box=297,376,878,461 size=700x102
2026-12-03 12:43:38 UTC  CROP  P05 P05_c01.jpg scan_box=288,464,616,556 size=700x196
2026-12-03 12:43:38 UTC  CROP  P06 P06_c01.jpg scan_box=1038,417,1275,508 size=700x269
2026-12-03 12:43:38 UTC  CROP  P07 P07_c01.jpg scan_box=985,486,1312,562 size=700x163
2026-12-03 12:43:38 UTC  CROP  P08 P08_c01.jpg scan_box=297,592,681,697 size=700x191
2026-12-03 12:43:38 UTC  CROP  P11 P11_c01.jpg scan_box=985,869,1643,949 size=700x85
2026-12-03 12:43:38 UTC  CROP  P11 P11_c02.jpg scan_box=565,906,714,999 size=700x437
2026-12-03 12:43:38 UTC  CROP  P12 P12_c01.jpg scan_box=580,1076,811,1192 size=700x352
2026-12-03 12:43:39 UTC  CROP  P12 P12_c02.jpg scan_box=817,1132,1045,1244 size=700x344
2026-12-03 12:43:39 UTC  CROP  P12 P12_c03.jpg scan_box=1227,1022,1465,1130 size=700x318
2026-12-03 12:44:43 UTC  CROP  P14 P14_c01.jpg scan_box=549,1344,729,1426 size=700x319
2026-12-03 12:44:43 UTC  CROP  P15 P15_c01.jpg scan_box=1475,1258,1579,1341 size=700x559
2026-12-03 12:44:43 UTC  CROP  P16 P16_c01.jpg scan_box=1192,1333,1520,1444 size=700x237
2026-12-03 12:44:43 UTC  CROP  P17 P17_c01.jpg scan_box=379,1515,645,1604 size=700x234
2026-12-03 12:44:43 UTC  CROP  P18 P18_c01.jpg scan_box=956,1395,1414,1536 size=700x216
2026-12-03 12:44:43 UTC  CROP  P20 P20_c01.jpg scan_box=292,1620,648,1721 size=700x199
2026-12-03 12:44:43 UTC  CROP  P23 P23_c01.jpg scan_box=840,1691,1517,1800 size=700x113
2026-12-03 12:44:43 UTC  CROP  P26 P26_c01.jpg scan_box=622,2047,830,2120 size=700x246
2026-12-03 12:44:44 UTC  CROP  P27 P27_c01.jpg scan_box=796,2212,1295,2324 size=700x157
2026-12-03 12:45:17 UTC  CROP  P27 P27_c02.jpg scan_box=513,2245,787,2334 size=700x227
2026-12-03 12:45:54 UTC  READINGS  places=18 letters=35 seen_sha256=3206fa541b97d42bf4b02dbc61f11c2200f078b48ae9855f31ecc0b8972bd2ce
2026-12-03 12:48:26 UTC  APPLY  places=18 changed=8 page_sha256=8bd1bc1d8a89a83f12fb808f052b81514dacfa05460ceba0ff3edefdf34c830a answers_sha256=5c94982cad23e9072537871dca5b0c4f3577549a779ff77499de5bb01f9235b9 unknown_commands=0
2026-12-03 12:48:26 UTC  DONE  all conditions hold
```
