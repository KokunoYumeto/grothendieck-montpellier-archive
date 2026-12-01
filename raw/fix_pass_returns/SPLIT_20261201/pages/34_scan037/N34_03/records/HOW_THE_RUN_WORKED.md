# How the run worked: N34_03_34_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_03_34_037

Page: cote 34, scan 37. Written by tools/done.py from out/progress.log, 2026-12-01 18:25:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 22 |

| confidence | places |
|---|---|
| high | 29 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 17:52:33 UTC  PLACES  places=33 pictures=5 his=0 placed_by_map=34
2026-12-01 17:54:06 UTC  CROP  P01 P01_c01.jpg scan_box=903,77,1249,163 size=700x174
2026-12-01 17:54:06 UTC  CROP  P04 P04_c01.jpg scan_box=473,380,554,450 size=700x605
2026-12-01 17:54:06 UTC  CROP  P05 P05_c01.jpg scan_box=916,390,1229,454 size=700x143
2026-12-01 17:54:06 UTC  CROP  P06 P06_c01.jpg scan_box=316,525,383,583 size=700x606
2026-12-01 17:54:06 UTC  CROP  P08 P08_c01.jpg scan_box=562,519,638,595 size=700x700
2026-12-01 17:54:06 UTC  CROP  P09 P09_c01.jpg scan_box=722,464,882,530 size=700x289
2026-12-01 17:54:07 UTC  CROP  P11 P11_c01.jpg scan_box=332,657,403,736 size=629x700
2026-12-01 17:54:07 UTC  CROP  P12 P12_c01.jpg scan_box=620,615,810,693 size=700x287
2026-12-01 17:54:07 UTC  CROP  P13 P13_c01.jpg scan_box=662,663,857,727 size=700x230
2026-12-01 17:54:07 UTC  CROP  P15 P15_c01.jpg scan_box=1429,735,1602,799 size=700x259
2026-12-01 17:54:07 UTC  CROP  P17 P17_c01.jpg scan_box=606,821,708,882 size=700x419
2026-12-01 17:54:08 UTC  CROP  P18 P18_c01.jpg scan_box=741,802,817,869 size=700x617
2026-12-01 17:54:08 UTC  CROP  P19 P19_c01.jpg scan_box=830,807,1142,872 size=700x146
2026-12-01 17:54:08 UTC  CROP  P21 P21_c01.jpg scan_box=1077,885,1244,945 size=700x251
2026-12-01 17:54:08 UTC  CROP  P24 P24_c01.jpg scan_box=909,935,1100,1001 size=700x242
2026-12-01 17:54:08 UTC  CROP  P25 P25_c01.jpg scan_box=1254,947,1348,1016 size=700x514
2026-12-01 17:54:08 UTC  CROP  P27 P27_c01.jpg scan_box=635,1072,897,1130 size=700x155
2026-12-01 17:54:09 UTC  CROP  P28 P28_c01.jpg scan_box=1355,1050,1608,1104 size=700x149
2026-12-01 17:54:09 UTC  CROP  P30 P30_c01.jpg scan_box=517,1233,868,1294 size=700x122
2026-12-01 17:54:09 UTC  CROP  P30 P30_c02.jpg scan_box=1097,1213,1206,1283 size=700x450
2026-12-01 17:54:10 UTC  CROP  P32 P32_c01.jpg scan_box=530,1296,925,1354 size=700x103
2026-12-01 17:54:10 UTC  CROP  P34 P34_c01.jpg scan_box=1389,1357,1580,1449 size=700x337
2026-12-01 17:54:10 UTC  CROP  P38 P38_c01.jpg scan_box=1006,1447,1171,1524 size=700x327
2026-12-01 17:54:10 UTC  CROP  P43 P43_c01.jpg scan_box=718,1811,1044,1878 size=700x144
2026-12-01 17:54:11 UTC  CROP  P46 P46_c01.jpg scan_box=413,1927,591,1998 size=700x279
2026-12-01 17:54:11 UTC  CROP  P48 P48_c01.jpg scan_box=689,1971,837,2015 size=700x208
2026-12-01 17:55:05 UTC  CROP  P19 P19_c02.jpg scan_box=1051,808,1129,866 size=700x521
2026-12-01 17:55:07 UTC  CROP  P27 P27_c02.jpg scan_box=754,1070,845,1122 size=700x400
2026-12-01 17:55:07 UTC  CROP  P48 P48_c02.jpg scan_box=1128,1999,1237,2043 size=700x283 on=G05
2026-12-01 17:56:03 UTC  READINGS  places=33 letters=66 seen_sha256=5d1d1baeb3b1bb3773c9d99b61c75ece5b1f1fa6eef4aca5cf909b4199b19b86
2026-12-01 17:57:16 UTC  CROP  P09 P09_c02.jpg scan_box=636,523,717,577 size=700x467
2026-12-01 17:57:16 UTC  CROP  P30 P30_c03.jpg scan_box=269,1277,710,1334 size=700x90
2026-12-01 17:57:16 UTC  CROP  P36 P36_c01.jpg scan_box=405,1461,910,1533 size=700x100
2026-12-01 17:57:17 UTC  CROP  P46 P46_c02.jpg scan_box=501,1917,584,1990 size=700x616
2026-12-01 17:59:07 UTC  APPLY  places=33 changed=6 page_sha256=219262d3c7e17c8f32e47e7873aefd6d4a893ad842d75231ef6bef27fc058eb5 answers_sha256=1b8bc3dfb89a9bf9738f3adfe7c7de70e8139822327742e51099e97409cc2afc unknown_commands=0
2026-12-01 17:59:08 UTC  DONE  all conditions hold
2026-12-01 18:14:31 UTC  APPLY  places=33 changed=6 page_sha256=219262d3c7e17c8f32e47e7873aefd6d4a893ad842d75231ef6bef27fc058eb5 answers_sha256=d7ad5c170bca8088731fc8813021dc325d4ab8c6296cfd919c620436175562f5 unknown_commands=0
2026-12-01 18:14:32 UTC  DONE  all conditions hold
2026-12-01 18:16:01 UTC  APPLY  places=33 changed=6 page_sha256=219262d3c7e17c8f32e47e7873aefd6d4a893ad842d75231ef6bef27fc058eb5 answers_sha256=1e950a06387b9404c4a94e9eef7d57cc11971b643faff9c24a33637319ee4d64 unknown_commands=0
2026-12-01 18:16:01 UTC  DONE  all conditions hold
2026-12-01 18:25:39 UTC  DONE  all conditions hold
```
