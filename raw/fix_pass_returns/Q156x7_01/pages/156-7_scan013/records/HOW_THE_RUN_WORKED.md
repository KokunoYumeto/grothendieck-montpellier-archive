# How the run worked: Q156x7_01_156-7_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_01_156-7_013

Page: cote 156-7, scan 13. Written by tools/done.py from out/progress.log, 2026-12-03 09:07:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 8 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 21 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:59:18 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=27
2026-12-03 09:00:42 UTC  CROP  P01 P01_c01.jpg scan_box=1043,72,1281,151 size=700x232
2026-12-03 09:00:42 UTC  CROP  P02 P02_c01.jpg scan_box=245,156,447,242 size=700x298
2026-12-03 09:00:42 UTC  CROP  P03 P03_c01.jpg scan_box=819,159,952,230 size=700x374
2026-12-03 09:00:43 UTC  CROP  P04 P04_c01.jpg scan_box=1201,157,1368,236 size=700x331
2026-12-03 09:00:43 UTC  CROP  P05 P05_c01.jpg scan_box=244,238,467,344 size=700x333
2026-12-03 09:00:43 UTC  CROP  P07 P07_c01.jpg scan_box=959,258,1321,335 size=700x149
2026-12-03 09:00:43 UTC  CROP  P09 P09_c01.jpg scan_box=224,521,474,648 size=700x356
2026-12-03 09:00:43 UTC  CROP  P10 P10_c01.jpg scan_box=421,757,758,863 size=700x220
2026-12-03 09:00:43 UTC  CROP  P11 P11_c01.jpg scan_box=484,917,628,1029 size=700x544
2026-12-03 09:00:43 UTC  CROP  P12 P12_c01.jpg scan_box=804,878,1598,993 size=700x101
2026-12-03 09:00:44 UTC  CROP  P13 P13_c01.jpg scan_box=368,1002,707,1104 size=700x211
2026-12-03 09:00:44 UTC  CROP  P14 P14_c01.jpg scan_box=940,1155,1299,1247 size=700x179
2026-12-03 09:00:44 UTC  CROP  P15 P15_c01.jpg scan_box=496,1195,1065,1388 size=700x237
2026-12-03 09:00:44 UTC  CROP  P16 P16_c01.jpg scan_box=753,1254,1068,1340 size=700x191
2026-12-03 09:00:44 UTC  CROP  P17 P17_c01.jpg scan_box=738,1575,928,1654 size=700x291
2026-12-03 09:00:44 UTC  CROP  P18 P18_c01.jpg scan_box=688,1625,941,1730 size=700x291
2026-12-03 09:00:44 UTC  CROP  P19 P19_c01.jpg scan_box=266,1735,422,1818 size=700x372
2026-12-03 09:00:45 UTC  CROP  P20 P20_c01.jpg scan_box=806,1663,1521,1860 size=700x193
2026-12-03 09:00:45 UTC  CROP  P21 P21_c01.jpg scan_box=933,1823,1081,1916 size=700x440
2026-12-03 09:00:45 UTC  CROP  P22 P22_c01.jpg scan_box=270,1965,402,2044 size=700x419
2026-12-03 09:00:45 UTC  CROP  P23 P23_c01.jpg scan_box=584,1936,711,2018 size=700x452
2026-12-03 09:00:45 UTC  CROP  P24 P24_c01.jpg scan_box=1319,1956,1617,2052 size=700x226
2026-12-03 09:00:45 UTC  CROP  P25 P25_c01.jpg scan_box=801,2061,951,2140 size=700x369
2026-12-03 09:00:45 UTC  CROP  P26 P26_c01.jpg scan_box=14,2226,484,2358 size=700x197
2026-12-03 09:00:46 UTC  CROP  P27 P27_c01.jpg scan_box=588,2227,996,2345 size=700x202
2026-12-03 09:00:46 UTC  CROP  P28 P28_c01.jpg scan_box=11,2220,435,2360 size=700x231 on=G05
2026-12-03 09:02:20 UTC  CROP  P27 P27_c02.jpg scan_box=988,2249,1238,2331 size=700x230
2026-12-03 09:03:04 UTC  READINGS  places=26 letters=47 seen_sha256=165f3d85d35c35074ea7e364234a49e7e015e399a842db218f29450f132a96f3
2026-12-03 09:04:37 UTC  CROP  P14 P14_c02.jpg scan_box=1039,431,1179,518 size=700x435 on=G02
2026-12-03 09:07:11 UTC  APPLY  places=26 changed=14 page_sha256=3124a35f89da9f89def9f22a25d46d367b3fe1c82e92b76be4687f1911602e98 answers_sha256=26a76700dbd253483241d4c644cea1f7e5ab8847cf5cbea4046942b892ffb90e unknown_commands=0
2026-12-03 09:07:11 UTC  DONE  all conditions hold
```
