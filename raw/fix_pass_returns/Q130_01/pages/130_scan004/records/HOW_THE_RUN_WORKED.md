# How the run worked: Q130_01_130_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_01_130_004

Page: cote 130, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 12:53:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 14 |
| kept, without a close-up | 3 |

Changed without a close-up: X01 (none (G03 x0.84)).

## The log

```
2026-12-02 12:22:38 UTC  PLACES  places=25 pictures=5 his=0 placed_by_map=31
2026-12-02 12:24:12 UTC  CROP  P02 P02_c01.jpg scan_box=869,107,1096,189 size=700x253
2026-12-02 12:24:13 UTC  CROP  P03 P03_c01.jpg scan_box=505,183,586,234 size=700x441
2026-12-02 12:24:13 UTC  CROP  P04 P04_c01.jpg scan_box=1265,174,1352,238 size=700x515
2026-12-02 12:24:13 UTC  CROP  P05 P05_c01.jpg scan_box=893,288,1089,342 size=700x193
2026-12-02 12:24:13 UTC  CROP  P06 P06_c01.jpg scan_box=1095,227,1559,343 size=700x175
2026-12-02 12:24:13 UTC  CROP  P07 P07_c01.jpg scan_box=614,370,820,452 size=700x279
2026-12-02 12:24:14 UTC  CROP  P09 P09_c01.jpg scan_box=416,467,779,544 size=700x148
2026-12-02 12:24:14 UTC  CROP  P10 P10_c01.jpg scan_box=570,798,764,874 size=700x274
2026-12-02 12:24:14 UTC  CROP  P11 P11_c01.jpg scan_box=868,769,1170,841 size=700x167
2026-12-02 12:24:14 UTC  CROP  P12 P12_c01.jpg scan_box=842,867,1138,1005 size=700x326
2026-12-02 12:24:14 UTC  CROP  P12 P12_c02.jpg scan_box=1167,870,1395,961 size=700x279
2026-12-02 12:24:15 UTC  CROP  P14 P14_c01.jpg scan_box=510,1105,580,1229 size=395x700
2026-12-02 12:24:15 UTC  CROP  P17 P17_c01.jpg scan_box=234,1247,319,1304 size=700x469
2026-12-02 12:24:15 UTC  CROP  P18 P18_c01.jpg scan_box=369,1227,552,1335 size=700x413
2026-12-02 12:24:15 UTC  CROP  P21 P21_c01.jpg scan_box=263,1349,344,1422 size=700x631
2026-12-02 12:24:15 UTC  CROP  P25 P25_c01.jpg scan_box=1240,1405,1524,1481 size=700x187
2026-12-02 12:24:15 UTC  CROP  P26 P26_c01.jpg scan_box=662,1528,858,1599 size=700x254
2026-12-02 12:24:16 UTC  CROP  P28 P28_c01.jpg scan_box=334,1943,550,2020 size=700x250
2026-12-02 12:24:16 UTC  CROP  P29 P29_c01.jpg scan_box=918,1897,1173,1965 size=700x187
2026-12-02 12:24:16 UTC  CROP  P31 P31_c01.jpg scan_box=1211,1946,1399,2024 size=700x290
2026-12-02 12:24:16 UTC  CROP  P32 P32_c01.jpg scan_box=1614,1952,1690,2037 size=626x700
2026-12-02 12:24:17 UTC  CROP  P33 P33_c01.jpg scan_box=19,784,367,1339 size=439x700 on=page.jpg
2026-12-02 12:25:37 UTC  READINGS  places=25 letters=49 seen_sha256=1157fd96a95e9f36f09dbcee369a7cd4c377e7fb595b65f0c995bc1a9a17f4e1
2026-12-02 12:27:37 UTC  CROP  P07 P07_c02.jpg scan_box=373,376,588,437 size=700x199
2026-12-02 12:27:37 UTC  CROP  P16 P16_c01.jpg scan_box=685,1108,1031,1185 size=700x156
2026-12-02 12:27:38 UTC  CROP  P33 P33_c02.jpg scan_box=7,868,348,1335 size=511x700 on=page.jpg
2026-12-02 12:30:55 UTC  APPLY  places=25 changed=9 page_sha256=a071a9ff67ae42c8ec18e33fde2d08e30ae79689cebf52e07af338bff0c38d5a answers_sha256=09ff2382782558de443fbdd3f1ae1cdee533adf21ac3543885b033cdabb8b03f unknown_commands=0
2026-12-02 12:30:55 UTC  DONE  all conditions hold
2026-12-02 12:53:59 UTC  DONE  all conditions hold
```
