# How the run worked: Q160_01_160_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q160_01_160_004

Page: cote 160, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:29:30 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=37
2026-12-02 08:30:32 UTC  CROP  P01 P01_c01.jpg scan_box=268,50,1040,227 size=700x160
2026-12-02 08:30:33 UTC  CROP  P02 P02_c01.jpg scan_box=303,231,515,316 size=700x281
2026-12-02 08:30:33 UTC  CROP  P03 P03_c01.jpg scan_box=768,208,975,317 size=700x369
2026-12-02 08:30:33 UTC  CROP  P07 P07_c01.jpg scan_box=1084,313,1294,408 size=700x317
2026-12-02 08:30:33 UTC  CROP  P09 P09_c01.jpg scan_box=727,434,1428,658 size=700x224
2026-12-02 08:30:33 UTC  CROP  P10 P10_c01.jpg scan_box=342,681,864,770 size=700x119
2026-12-02 08:30:34 UTC  CROP  P10 P10_c02.jpg scan_box=1040,670,1548,772 size=700x141
2026-12-02 08:30:34 UTC  CROP  P11 P11_c01.jpg scan_box=526,775,1156,871 size=700x107
2026-12-02 08:30:34 UTC  CROP  P11 P11_c02.jpg scan_box=509,877,974,1091 size=700x322
2026-12-02 08:30:34 UTC  CROP  P11 P11_c03.jpg scan_box=1400,885,1615,1099 size=700x697
2026-12-02 08:30:34 UTC  CROP  P11 P11_c04.jpg scan_box=512,1183,1128,1295 size=700x127
2026-12-02 08:30:34 UTC  CROP  P12 P12_c01.jpg scan_box=454,1311,592,1408 size=700x492
2026-12-02 08:30:35 UTC  CROP  P14 P14_c01.jpg scan_box=1321,1330,1478,1401 size=700x317
2026-12-02 08:30:35 UTC  CROP  P16 P16_c01.jpg scan_box=783,1439,898,1507 size=700x414
2026-12-02 08:30:35 UTC  CROP  P19 P19_c01.jpg scan_box=603,1643,1135,1728 size=700x112
2026-12-02 08:30:35 UTC  CROP  P20 P20_c01.jpg scan_box=537,1746,695,1811 size=700x288
2026-12-02 08:30:35 UTC  CROP  P22 P22_c01.jpg scan_box=489,1846,546,1903 size=700x700
2026-12-02 08:30:35 UTC  CROP  P23 P23_c01.jpg scan_box=537,1835,740,1903 size=700x234
2026-12-02 08:30:36 UTC  CROP  P24 P24_c01.jpg scan_box=811,1830,1187,1909 size=700x147
2026-12-02 08:30:36 UTC  CROP  P25 P25_c01.jpg scan_box=378,1900,1164,1967 size=700x60
2026-12-02 08:30:36 UTC  CROP  P27 P27_c01.jpg scan_box=813,1937,1043,2050 size=700x344
2026-12-02 08:30:36 UTC  CROP  P29 P29_c01.jpg scan_box=1184,1919,1411,2038 size=700x367
2026-12-02 08:30:36 UTC  CROP  P31 P31_c01.jpg scan_box=372,2048,711,2135 size=700x180
2026-12-02 08:30:36 UTC  CROP  P32 P32_c01.jpg scan_box=849,2085,1155,2196 size=700x254
2026-12-02 08:30:36 UTC  CROP  P33 P33_c01.jpg scan_box=1215,2080,1461,2190 size=700x313
2026-12-02 08:30:37 UTC  CROP  P34 P34_c01.jpg scan_box=590,2184,664,2269 size=609x700
2026-12-02 08:30:37 UTC  CROP  P35 P35_c01.jpg scan_box=953,2193,1176,2293 size=700x314
2026-12-02 08:30:37 UTC  CROP  P36 P36_c01.jpg scan_box=1290,2177,1647,2294 size=700x229
2026-12-02 08:30:37 UTC  CROP  P37 P37_c01.jpg scan_box=783,2259,1085,2347 size=700x204
2026-12-02 08:31:39 UTC  CROP  P11 P11_c05.jpg scan_box=707,780,1087,868 size=700x162
2026-12-02 08:31:39 UTC  CROP  P31 P31_c02.jpg scan_box=712,2051,1278,2115 size=700x79
2026-12-02 08:32:36 UTC  READINGS  places=25 letters=50 seen_sha256=2c95adb2f83c6375646d895880105f718837a7da5924868322bfddd180484b9f
2026-12-02 08:34:11 UTC  CROP  P15 P15_c01.jpg scan_box=381,1396,595,1490 size=700x307 on=G04
2026-12-02 08:35:56 UTC  APPLY  places=25 changed=8 page_sha256=006193020a4f4795a17a73407b22964e30779eebdbe84fc3ac96d36b0e507e20 answers_sha256=e7f045c6aa3c5c96e84575f787e943c42a80cdae9aa122088327be61e7e56513 unknown_commands=0
2026-12-02 08:35:57 UTC  DONE  all conditions hold
2026-12-02 09:01:32 UTC  DONE  all conditions hold
```
