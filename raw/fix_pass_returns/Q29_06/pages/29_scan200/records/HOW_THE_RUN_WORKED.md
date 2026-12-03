# How the run worked: Q29_06_29_200

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_06_29_200

Page: cote 29, scan 200. Written by tools/done.py from out/progress.log, 2026-12-03 09:29:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 23 |
| low | 6 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 20 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:44:49 UTC  PLACES  places=31 pictures=5 his=2 placed_by_map=52
2026-12-03 08:46:24 UTC  CROP  P04 P04_c01.jpg scan_box=917,126,1562,196 size=700x76
2026-12-03 08:46:24 UTC  CROP  P10 P10_c01.jpg scan_box=1396,252,1569,311 size=700x239
2026-12-03 08:46:24 UTC  CROP  P11 P11_c01.jpg scan_box=812,319,1571,412 size=700x86
2026-12-03 08:46:24 UTC  CROP  P12 P12_c01.jpg scan_box=715,432,848,522 size=700x474
2026-12-03 08:46:24 UTC  CROP  P13 P13_c01.jpg scan_box=763,512,886,581 size=700x393
2026-12-03 08:46:24 UTC  CROP  P14 P14_c01.jpg scan_box=1160,465,1392,557 size=700x278
2026-12-03 08:46:25 UTC  CROP  P15 P15_c01.jpg scan_box=955,579,1211,681 size=700x279
2026-12-03 08:46:25 UTC  CROP  P18 P18_c01.jpg scan_box=137,483,502,793 size=700x595
2026-12-03 08:46:25 UTC  CROP  P19 P19_c01.jpg scan_box=1084,718,1536,814 size=700x149
2026-12-03 08:46:25 UTC  CROP  P21 P21_c01.jpg scan_box=652,849,773,922 size=700x422
2026-12-03 08:46:25 UTC  CROP  P23 P23_c01.jpg scan_box=561,1033,642,1080 size=700x406
2026-12-03 08:46:25 UTC  CROP  P24 P24_c01.jpg scan_box=903,974,1138,1036 size=700x185
2026-12-03 08:46:26 UTC  CROP  P27 P27_c01.jpg scan_box=1285,1027,1660,1131 size=700x194
2026-12-03 08:46:26 UTC  CROP  P28 P28_c01.jpg scan_box=283,1113,788,1211 size=700x136
2026-12-03 08:46:26 UTC  CROP  P29 P29_c01.jpg scan_box=861,1100,1165,1166 size=700x152
2026-12-03 08:46:26 UTC  CROP  P30 P30_c01.jpg scan_box=285,1170,574,1268 size=700x237
2026-12-03 08:46:26 UTC  CROP  P32 P32_c01.jpg scan_box=865,1232,1143,1316 size=700x212
2026-12-03 08:46:26 UTC  CROP  P37 P37_c01.jpg scan_box=924,1596,1032,1662 size=700x428
2026-12-03 08:46:26 UTC  CROP  P38 P38_c01.jpg scan_box=1263,1565,1381,1674 size=700x647
2026-12-03 08:46:27 UTC  CROP  P39 P39_c01.jpg scan_box=672,1649,1156,1712 size=700x91
2026-12-03 08:46:27 UTC  CROP  P42 P42_c01.jpg scan_box=839,1830,1318,1902 size=700x105
2026-12-03 08:46:46 UTC  CROP  X01 X01_c01.jpg scan_box=624,1270,788,1361 size=700x388 on=G03
2026-12-03 08:46:46 UTC  CROP  P50 P50_c01.jpg scan_box=303,2077,714,2131 size=700x92
2026-12-03 08:48:02 UTC  READINGS  places=31 letters=61 seen_sha256=e0cb29f43ba8fb8a25176fb4938373e3290a58500e9d2d547d0e70276e490e5f
2026-12-03 08:49:22 UTC  CROP  P19 P19_c02.jpg scan_box=1359,706,1520,814 size=700x470
2026-12-03 08:49:22 UTC  CROP  P34 P34_c01.jpg scan_box=267,1363,655,1447 size=700x152
2026-12-03 08:49:23 UTC  CROP  P40 P40_c01.jpg scan_box=1126,1675,1588,1778 size=700x156
2026-12-03 08:49:23 UTC  CROP  P35 P35_c01.jpg scan_box=284,1625,667,1726 size=700x185
2026-12-03 08:49:23 UTC  CROP  P16 P16_c01.jpg scan_box=1386,555,1521,630 size=700x389
2026-12-03 08:49:23 UTC  CROP  P01 P01_c01.jpg scan_box=255,59,680,144 size=700x140
2026-12-03 08:50:26 UTC  CROP  P50 P50_c02.jpg scan_box=459,2078,587,2128 size=700x273
2026-12-03 08:50:27 UTC  CROP  P12 P12_c02.jpg scan_box=725,447,844,514 size=700x394
2026-12-03 08:50:27 UTC  CROP  P24 P24_c02.jpg scan_box=1022,980,1135,1035 size=700x341
2026-12-03 08:52:37 UTC  CROP  X01 X01_c02.jpg scan_box=459,2078,587,2128 size=700x273 on=G05
2026-12-03 08:52:39 UTC  APPLY  places=31 changed=8 page_sha256=37e492fbc9d0a328d13892ab25bd84b5e8d929447ba033adc8d2b5b62f835a98 answers_sha256=4c17c033a8fa9273cfb8f5bc34320a7d3c4e30c43d33880c3bc6e05e5f4cf4c5 unknown_commands=0
2026-12-03 08:52:39 UTC  DONE  all conditions hold
2026-12-03 09:26:46 UTC  APPLY  places=31 changed=8 page_sha256=6b6410f6495020847fa99f1cdddb08bd7c3ed4ef53a9cddd09fd8d406fc81992 answers_sha256=fb1e395fe0ae1e4b3756cefc8423027e6aaaa467d6b79366c38dd764200be806 unknown_commands=0
2026-12-03 09:26:46 UTC  DONE  all conditions hold
2026-12-03 09:29:23 UTC  DONE  all conditions hold
```
