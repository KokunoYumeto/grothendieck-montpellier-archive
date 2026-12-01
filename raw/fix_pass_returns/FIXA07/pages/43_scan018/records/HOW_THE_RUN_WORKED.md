# How the run worked: FIXA07_43_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA07_43_018

Page: cote 43, scan 18. Written by tools/done.py from out/progress.log, 2026-12-01 10:58:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:15:24 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=0
2026-12-01 10:16:02 UTC  CROP  P01 P01_c01.jpg scan_box=255,72,500,206 size=700x383 on=page.jpg
2026-12-01 10:16:03 UTC  CROP  P01 P01_c02.jpg scan_box=575,72,786,217 size=700x481 on=page.jpg
2026-12-01 10:16:04 UTC  CROP  P01 P01_c03.jpg scan_box=339,194,568,335 size=700x431 on=page.jpg
2026-12-01 10:16:05 UTC  CROP  P01 P01_c04.jpg scan_box=625,209,938,335 size=700x282 on=page.jpg
2026-12-01 10:16:06 UTC  CROP  P02 P02_c01.jpg scan_box=904,121,1030,187 size=700x367 on=page.jpg
2026-12-01 10:16:07 UTC  CROP  P03 P03_c01.jpg scan_box=599,389,757,486 size=700x430
2026-12-01 10:16:23 UTC  CROP  P04 P04_c01.jpg scan_box=766,684,1055,772 size=700x213 on=G01
2026-12-01 10:16:24 UTC  CROP  P04 P04_c02.jpg scan_box=1112,851,1603,912 size=700x87 on=G02
2026-12-01 10:16:25 UTC  CROP  P05 P05_c01.jpg scan_box=556,945,774,1056 size=700x356 on=page.jpg
2026-12-01 10:16:26 UTC  CROP  P06 P06_c01.jpg scan_box=1457,987,1678,1151 size=700x519 on=page.jpg
2026-12-01 10:16:27 UTC  CROP  P07 P07_c01.jpg scan_box=573,1227,683,1322 size=700x605
2026-12-01 10:16:28 UTC  CROP  P08 P08_c01.jpg scan_box=1018,1253,1494,1327 size=700x109
2026-12-01 10:16:29 UTC  CROP  P09 P09_c01.jpg scan_box=284,1355,436,1436 size=700x373
2026-12-01 10:16:42 UTC  CROP  P10 P10_c01.jpg scan_box=1237,1354,1540,1460 size=700x245
2026-12-01 10:16:43 UTC  CROP  P11 P11_c01.jpg scan_box=685,1391,1060,1468 size=700x144
2026-12-01 10:16:44 UTC  CROP  P13 P13_c01.jpg scan_box=1069,1468,1479,1550 size=700x140
2026-12-01 10:16:45 UTC  CROP  P16 P16_c01.jpg scan_box=1091,1751,1400,1838 size=700x197 on=G04
2026-12-01 10:16:46 UTC  CROP  P17 P17_c01.jpg scan_box=282,1833,874,1944 size=700x131 on=page.jpg
2026-12-01 10:16:47 UTC  CROP  P17 P17_c02.jpg scan_box=862,1833,1358,1933 size=700x141 on=page.jpg
2026-12-01 10:16:48 UTC  CROP  P04 P04_c03.jpg scan_box=1275,765,1604,848 size=700x177 on=G02
2026-12-01 10:17:01 UTC  CROP  P12 P12_c01.jpg scan_box=292,1479,522,1542 size=700x192
2026-12-01 10:17:02 UTC  CROP  P14 P14_c01.jpg scan_box=748,1565,1036,1643 size=700x190
2026-12-01 10:17:03 UTC  CROP  P15 P15_c01.jpg scan_box=301,1650,605,1735 size=700x196
2026-12-01 10:17:04 UTC  CROP  P04 P04_c04.jpg scan_box=205,594,786,701 size=700x129 on=page.jpg
2026-12-01 10:17:05 UTC  CROP  P04 P04_c05.jpg scan_box=198,758,732,968 size=700x275 on=page.jpg
2026-12-01 10:17:48 UTC  READINGS  places=17 letters=31 seen_sha256=3e923eed5f139e5f7ff613a2e3d0e24740143626cffdae96a82ad065bef51641
2026-12-01 10:18:34 UTC  APPLY  places=17 changed=12 page_sha256=2837e1150e1f638d6efee3d7c9512117c09a8193a044b818925ad109a04ed46d answers_sha256=a109d06e0f655051b85c2971460823bd82305c01ba9db39aea32577fe0382a14 unknown_commands=0
2026-12-01 10:18:56 UTC  APPLY  places=17 changed=13 page_sha256=2d0e589fc1c3efe6b4fd887445c7cb5e64b1ee654f09a058231a912708a1cb0f answers_sha256=f6e43c43bd04c5963d610ea3ba0ec4f6c98323ec79ab166e1c18a4e1ef07b37a unknown_commands=0
2026-12-01 10:18:56 UTC  DONE  all conditions hold
2026-12-01 10:56:56 UTC  DONE  all conditions hold
2026-12-01 10:58:14 UTC  DONE  all conditions hold
```
