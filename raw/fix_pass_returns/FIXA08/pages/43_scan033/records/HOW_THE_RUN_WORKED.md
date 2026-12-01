# How the run worked: FIXA08_43_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA08_43_033

Page: cote 43, scan 33. Written by tools/done.py from out/progress.log, 2026-12-01 11:23:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:01:22 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=0
2026-12-01 11:01:39 UTC  CROP  P02 P02_c01.jpg scan_box=304,324,692,471 size=700x265 on=page.jpg
2026-12-01 11:01:39 UTC  CROP  P02 P02_c02.jpg scan_box=675,308,988,479 size=700x382 on=page.jpg
2026-12-01 11:01:40 UTC  CROP  P02 P02_c03.jpg scan_box=948,312,1304,459 size=700x289 on=page.jpg
2026-12-01 11:01:40 UTC  CROP  P03 P03_c01.jpg scan_box=605,574,885,705 size=700x328
2026-12-01 11:01:41 UTC  CROP  P03 P03_c02.jpg scan_box=908,558,1292,706 size=700x270
2026-12-01 11:01:41 UTC  CROP  P04 P04_c01.jpg scan_box=687,862,855,1005 size=700x596
2026-12-01 11:01:42 UTC  CROP  P04 P04_c02.jpg scan_box=956,835,1222,998 size=700x429
2026-12-01 11:01:57 UTC  CROP  P04 P04_c03.jpg scan_box=1230,827,1458,1003 size=700x540
2026-12-01 11:01:57 UTC  CROP  P05 P05_c01.jpg scan_box=669,1075,994,1216 size=700x304
2026-12-01 11:01:58 UTC  CROP  P05 P05_c02.jpg scan_box=978,1057,1352,1216 size=700x298
2026-12-01 11:01:58 UTC  CROP  P06 P06_c01.jpg scan_box=925,1444,1129,1600 size=700x535
2026-12-01 11:01:59 UTC  CROP  P08 P08_c01.jpg scan_box=904,1586,1556,1700 size=700x122
2026-12-01 11:01:59 UTC  CROP  P10 P10_c01.jpg scan_box=349,1718,741,1825 size=700x191
2026-12-01 11:02:00 UTC  CROP  P11 P11_c01.jpg scan_box=770,1707,1310,1820 size=700x146
2026-12-01 11:02:16 UTC  CROP  P07 P07_c01.jpg scan_box=1189,1471,1307,1568 size=700x575
2026-12-01 11:02:16 UTC  CROP  P09 P09_c01.jpg scan_box=1463,1581,1567,1681 size=700x673
2026-12-01 11:02:17 UTC  CROP  P12 P12_c01.jpg scan_box=382,1813,842,1916 size=700x157
2026-12-01 11:02:18 UTC  CROP  P13 P13_c01.jpg scan_box=1420,1914,1644,2000 size=700x269
2026-12-01 11:02:18 UTC  CROP  P14 P14_c01.jpg scan_box=533,2026,1063,2184 size=700x209 on=page.jpg
2026-12-01 11:02:19 UTC  CROP  P14 P14_c02.jpg scan_box=1047,2022,1478,2180 size=700x257 on=page.jpg
2026-12-01 11:02:19 UTC  CROP  P14 P14_c03.jpg scan_box=1470,2014,1739,2180 size=700x432 on=page.jpg
2026-12-01 11:02:41 UTC  READINGS  places=14 letters=25 seen_sha256=e09bbb2d41f92ca924fdf3ef60d42bc79db557a661be81100fd7d280fdb7b36d
2026-12-01 11:03:21 UTC  APPLY  places=14 changed=10 page_sha256=5e468ea328e2ab87c269e18924d7fc1bba88fbef8b8b2854c6207167e0c6098b answers_sha256=bfd5c8396fa98bcb44c90cd5c93c94c4bff418dfb8a08d98c0997f90ce0b84ff unknown_commands=0
2026-12-01 11:03:37 UTC  DONE  all conditions hold
2026-12-01 11:23:22 UTC  DONE  all conditions hold
```
