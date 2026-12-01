# How the run worked: FIXA97_78_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA97_78_074

Page: cote 78, scan 74. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:07:39 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=0
2026-12-01 15:06:53 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=14
2026-12-01 15:07:42 UTC  CROP  P03 P03_c01.jpg scan_box=860,480,1044,587 size=700x407
2026-12-01 15:07:44 UTC  CROP  P04 P04_c01.jpg scan_box=1084,484,1276,591 size=700x390
2026-12-01 15:07:46 UTC  CROP  P06 P06_c01.jpg scan_box=1083,562,1264,620 size=700x224
2026-12-01 15:07:47 UTC  CROP  P07 P07_c01.jpg scan_box=571,851,836,931 size=700x211
2026-12-01 15:07:48 UTC  CROP  P07 P07_c02.jpg scan_box=582,923,844,1033 size=700x294
2026-12-01 15:07:50 UTC  CROP  P07 P07_c03.jpg scan_box=1235,763,1336,983 size=321x700
2026-12-01 15:07:52 UTC  CROP  P10 P10_c01.jpg scan_box=876,1246,1108,1350 size=700x314
2026-12-01 15:07:54 UTC  CROP  P12 P12_c01.jpg scan_box=1283,1361,1376,1422 size=700x459
2026-12-01 15:07:55 UTC  CROP  P13 P13_c01.jpg scan_box=1393,1310,1625,1366 size=700x169
2026-12-01 15:07:56 UTC  CROP  P14 P14_c01.jpg scan_box=1215,1534,1342,1642 size=700x595
2026-12-01 15:07:58 UTC  CROP  P14 P14_c02.jpg scan_box=1178,1653,1367,1760 size=700x396
2026-12-01 15:07:58 UTC  CROP  P14 P14_c03.jpg scan_box=543,1645,808,1734 size=700x235
2026-12-01 15:07:59 UTC  CROP  P15 P15_c01.jpg scan_box=1436,1863,1658,1967 size=700x328
2026-12-01 15:08:00 UTC  CROP  P16 P16_c01.jpg scan_box=321,1993,604,2094 size=700x250
2026-12-01 15:08:01 UTC  CROP  P17 P17_c01.jpg scan_box=654,1947,1240,2090 size=700x171
2026-12-01 15:08:02 UTC  CROP  P21 P21_c01.jpg scan_box=1018,2219,1567,2313 size=700x120
2026-12-01 15:08:03 UTC  CROP  P23 P23_c01.jpg scan_box=838,2290,1145,2346 size=700x128
2026-12-01 15:08:34 UTC  READINGS  places=14 letters=23 seen_sha256=e745f82211c1835e897222812971bae9927c33bd500b22ccd17f4ab2d94f3da4
2026-12-01 15:08:53 UTC  CROP  P07 P07_c04.jpg scan_box=585,924,697,1034 size=700x688
2026-12-01 15:08:55 UTC  CROP  P17 P17_c02.jpg scan_box=654,1946,1230,2029 size=700x101
2026-12-01 15:08:56 UTC  CROP  P15 P15_c02.jpg scan_box=1446,1869,1658,1950 size=700x267
2026-12-01 15:10:01 UTC  APPLY  places=14 changed=4 page_sha256=07d07ddc8b520b9fb3ed809f26facb4f3c07952743c0572cbffe16a0010627af answers_sha256=27e9058f6354c41cbfa66831b8a09c0ab805c663c3977da1430d6af0ede0039c unknown_commands=2
2026-12-01 15:10:27 UTC  APPLY  places=14 changed=4 page_sha256=8ab319d8a0fa6a7ea76d185a10d40abaef23171e6270ff11f9ec1c09c9b351ed answers_sha256=b9ec78be21b351f159a535b71f164f0d8f5917bea570734d7c28c8b400892eea unknown_commands=0
2026-12-01 15:10:29 UTC  DONE  all conditions hold
2026-12-01 15:43:47 UTC  DONE  all conditions hold
```
