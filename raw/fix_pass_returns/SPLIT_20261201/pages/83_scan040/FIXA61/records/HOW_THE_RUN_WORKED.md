# How the run worked: FIXA61_83_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA61_83_040

Page: cote 83, scan 40. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 15:29:50 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=13
2026-12-01 15:30:19 UTC  CROP  P01 P01_c01.jpg scan_box=903,157,1009,250 size=700x614
2026-12-01 15:30:19 UTC  CROP  P02 P02_c01.jpg scan_box=1132,239,1354,355 size=700x366
2026-12-01 15:30:19 UTC  CROP  P03 P03_c01.jpg scan_box=877,507,1038,690 size=616x700
2026-12-01 15:30:19 UTC  CROP  P03 P03_c02.jpg scan_box=1040,502,1180,682 size=544x700
2026-12-01 15:30:19 UTC  CROP  P04 P04_c01.jpg scan_box=1443,497,1596,639 size=700x650
2026-12-01 15:30:19 UTC  CROP  P06 P06_c01.jpg scan_box=183,247,718,630 size=700x501 on=page
2026-12-01 15:30:19 UTC  CROP  P06 P06_c02.jpg scan_box=384,246,565,361 size=700x445 on=G01
2026-12-01 15:30:19 UTC  CROP  P08 P08_c01.jpg scan_box=642,1064,834,1237 size=700x631
2026-12-01 15:30:19 UTC  CROP  P08 P08_c02.jpg scan_box=836,1065,982,1221 size=655x700
2026-12-01 15:30:19 UTC  CROP  P08 P08_c03.jpg scan_box=968,1069,1240,1189 size=700x309
2026-12-01 15:30:19 UTC  CROP  P09 P09_c01.jpg scan_box=1061,1216,1174,1327 size=700x688
2026-12-01 15:30:19 UTC  CROP  P10 P10_c01.jpg scan_box=1290,1241,1561,1387 size=700x377
2026-12-01 15:30:19 UTC  CROP  P11 P11_c01.jpg scan_box=717,1514,1084,1615 size=700x193
2026-12-01 15:30:20 UTC  CROP  P12 P12_c01.jpg scan_box=727,1625,1113,1724 size=700x180
2026-12-01 15:30:20 UTC  CROP  P13 P13_c01.jpg scan_box=483,1747,622,1889 size=685x700
2026-12-01 15:30:20 UTC  CROP  P14 P14_c01.jpg scan_box=803,1743,1268,1892 size=700x224
2026-12-01 15:30:20 UTC  CROP  P14 P14_c02.jpg scan_box=1233,1747,1619,1873 size=700x228
2026-12-01 15:30:20 UTC  CROP  P15 P15_c01.jpg scan_box=436,1884,664,1980 size=700x295
2026-12-01 15:31:03 UTC  CROP  P03 P03_c03.jpg scan_box=1088,538,1159,603 size=700x641
2026-12-01 15:31:03 UTC  CROP  P06 P06_c03.jpg scan_box=389,530,477,601 size=700x565 on=G01
2026-12-01 15:31:03 UTC  CROP  P09 P09_c02.jpg scan_box=1080,1230,1131,1270 size=700x549 on=G03
2026-12-01 15:31:03 UTC  CROP  P10 P10_c02.jpg scan_box=1493,1242,1569,1353 size=479x700
2026-12-01 15:31:03 UTC  CROP  P11 P11_c02.jpg scan_box=926,1520,1017,1591 size=700x546
2026-12-01 15:31:04 UTC  CROP  P12 P12_c02.jpg scan_box=893,1638,970,1706 size=700x618
2026-12-01 15:31:04 UTC  CROP  P14 P14_c03.jpg scan_box=883,1740,1070,1826 size=700x322
2026-12-01 15:31:04 UTC  CROP  P14 P14_c04.jpg scan_box=1124,1740,1267,1819 size=700x387
2026-12-01 15:31:04 UTC  CROP  P14 P14_c05.jpg scan_box=1344,1740,1484,1821 size=700x405
2026-12-01 15:31:04 UTC  CROP  P15 P15_c02.jpg scan_box=486,1884,566,1960 size=700x665
2026-12-01 15:31:38 UTC  REFUSED  readings.py: out/seen.tsv is missing: write one row for every place first (id, ink, reading).
2026-12-01 15:32:22 UTC  READINGS  places=13 letters=23 seen_sha256=ff27790a8edf8890feaf6024335913ae7779509ad817bd624c28b4aad2dfc78f
2026-12-01 15:33:06 UTC  CROP  P08 P08_c04.jpg scan_box=755,1168,812,1223 size=700x675
2026-12-01 15:33:06 UTC  CROP  P08 P08_c05.jpg scan_box=1148,1113,1231,1175 size=700x523
2026-12-01 15:33:06 UTC  CROP  P02 P02_c02.jpg scan_box=1139,253,1256,301 size=700x287
2026-12-01 15:33:06 UTC  CROP  P03 P03_c04.jpg scan_box=1087,540,1171,612 size=700x600
2026-12-01 15:33:06 UTC  CROP  P15 P15_c03.jpg scan_box=198,1870,601,1965 size=700x165
2026-12-01 15:34:32 UTC  APPLY  places=13 changed=10 page_sha256=c08fa30533756bf4d2b1773ae17a095f5e8dee14bcedcfbb293e3e683d220f91 answers_sha256=59d6ab7d7b5807d5703fd74036b86add84ba19a56150ef02b46df77d238bc773 unknown_commands=0
2026-12-01 15:34:49 UTC  DONE  all conditions hold
2026-12-01 15:44:08 UTC  DONE  all conditions hold
```
