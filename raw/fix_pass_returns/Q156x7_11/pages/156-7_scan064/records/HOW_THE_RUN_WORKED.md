# How the run worked: Q156x7_11_156-7_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_11_156-7_064

Page: cote 156-7, scan 64. Written by tools/done.py from out/progress.log, 2026-12-03 12:29:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 27 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 14 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:12:09 UTC  PLACES  places=33 pictures=4 his=0 placed_by_map=38
2026-12-03 12:14:15 UTC  CROP  P02 P02_c01.jpg scan_box=460,283,615,378 size=700x429
2026-12-03 12:14:15 UTC  CROP  P03 P03_c01.jpg scan_box=618,291,698,361 size=700x612
2026-12-03 12:14:15 UTC  CROP  P04 P04_c01.jpg scan_box=1221,217,1324,308 size=700x618
2026-12-03 12:14:16 UTC  CROP  P06 P06_c01.jpg scan_box=261,410,391,474 size=700x345
2026-12-03 12:14:16 UTC  CROP  P07 P07_c01.jpg scan_box=536,328,870,443 size=700x241
2026-12-03 12:14:16 UTC  CROP  P10 P10_c01.jpg scan_box=470,497,784,636 size=700x310
2026-12-03 12:14:16 UTC  CROP  P12 P12_c01.jpg scan_box=1282,522,1427,612 size=700x434
2026-12-03 12:14:16 UTC  CROP  P14 P14_c01.jpg scan_box=277,754,375,863 size=629x700
2026-12-03 12:14:17 UTC  CROP  P15 P15_c01.jpg scan_box=511,739,809,846 size=700x251
2026-12-03 12:14:17 UTC  CROP  P16 P16_c01.jpg scan_box=427,821,705,985 size=700x413
2026-12-03 12:14:17 UTC  CROP  P17 P17_c01.jpg scan_box=493,1023,780,1185 size=700x395
2026-12-03 12:14:17 UTC  CROP  P17 P17_c02.jpg scan_box=1090,1018,1647,1127 size=700x137
2026-12-03 12:14:17 UTC  CROP  P18 P18_c01.jpg scan_box=409,1180,557,1277 size=700x459
2026-12-03 12:14:17 UTC  CROP  P21 P21_c01.jpg scan_box=283,1394,776,1517 size=700x175
2026-12-03 12:14:17 UTC  CROP  P22 P22_c01.jpg scan_box=797,1355,1065,1457 size=700x266
2026-12-03 12:14:18 UTC  CROP  P23 P23_c01.jpg scan_box=739,1477,858,1583 size=700x624
2026-12-03 12:14:18 UTC  CROP  P25 P25_c01.jpg scan_box=238,1710,343,1791 size=700x540
2026-12-03 12:14:18 UTC  CROP  P27 P27_c01.jpg scan_box=1280,1754,1634,1849 size=700x188
2026-12-03 12:14:18 UTC  CROP  P28 P28_c01.jpg scan_box=1049,1858,1185,1928 size=700x360
2026-12-03 12:14:18 UTC  CROP  P29 P29_c01.jpg scan_box=1154,1813,1649,1944 size=700x185
2026-12-03 12:14:18 UTC  CROP  P30 P30_c01.jpg scan_box=582,1903,926,2011 size=700x220
2026-12-03 12:14:19 UTC  CROP  P31 P31_c01.jpg scan_box=813,1955,1430,2064 size=700x124
2026-12-03 12:14:19 UTC  CROP  P32 P32_c01.jpg scan_box=386,2107,651,2178 size=700x188
2026-12-03 12:14:19 UTC  CROP  P34 P34_c01.jpg scan_box=934,2110,1284,2184 size=700x148
2026-12-03 12:14:19 UTC  CROP  P35 P35_c01.jpg scan_box=949,2158,1273,2233 size=700x162
2026-12-03 12:14:19 UTC  CROP  P36 P36_c01.jpg scan_box=658,2241,1030,2334 size=700x175
2026-12-03 12:14:19 UTC  CROP  P37 P37_c01.jpg scan_box=952,2271,1237,2337 size=700x162
2026-12-03 12:14:19 UTC  CROP  P38 P38_c01.jpg scan_box=1111,2307,1326,2361 size=700x176
2026-12-03 12:14:20 UTC  CROP  P39 P39_c01.jpg scan_box=7,239,467,738 size=645x700
2026-12-03 12:14:20 UTC  CROP  P39 P39_c02.jpg scan_box=3,506,467,993 size=667x700
2026-12-03 12:14:20 UTC  CROP  P39 P39_c03.jpg scan_box=3,797,443,1228 size=700x686
2026-12-03 12:14:42 UTC  CROP  P38 P38_c02.jpg scan_box=1085,2264,1328,2360 size=700x277
2026-12-03 12:14:42 UTC  CROP  P32 P32_c02.jpg scan_box=416,2110,774,2193 size=700x162
2026-12-03 12:14:42 UTC  CROP  P07 P07_c02.jpg scan_box=585,350,732,400 size=700x238
2026-12-03 12:14:43 UTC  CROP  P39 P39_c04.jpg scan_box=215,175,551,514 size=694x700 on=page.jpg
2026-12-03 12:16:04 UTC  READINGS  places=33 letters=63 seen_sha256=4e9ff41a1900110cb40a87fa95456f1906fd0730c6edb88abe4b8b5ea6226588
2026-12-03 12:17:35 UTC  CROP  P27 P27_c02.jpg scan_box=1072,1762,1641,1931 size=700x208
2026-12-03 12:17:35 UTC  CROP  X01 X01_c01.jpg scan_box=219,358,408,467 size=700x404 on=G01
2026-12-03 12:26:26 UTC  APPLY  places=33 changed=14 page_sha256=a91cca37a13a19dd87ab898f236dac3012ad7fd32c339fb8da7383a29e2d5a6c answers_sha256=def9cd23e8b6e0db0f0a860487338410496f9f44c59f0b465e8f41d0a93d633b unknown_commands=0
2026-12-03 12:26:26 UTC  DONE  all conditions hold
2026-12-03 12:27:45 UTC  APPLY  places=33 changed=14 page_sha256=a91cca37a13a19dd87ab898f236dac3012ad7fd32c339fb8da7383a29e2d5a6c answers_sha256=1c8b1dbe7b7ca550642a3e27a505dd477c697b2caa2c2b6f38ff0859cc8a98c5 unknown_commands=0
2026-12-03 12:27:45 UTC  DONE  all conditions hold
2026-12-03 12:29:46 UTC  DONE  all conditions hold
```
