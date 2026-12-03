# How the run worked: Q29_18_29_110

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_18_29_110

Page: cote 29, scan 110. Written by tools/done.py from out/progress.log, 2026-12-03 15:50:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:02 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=23
2026-12-03 15:43:35 UTC  CROP  P01 P01_c01.jpg scan_box=696,91,808,146 size=700x344
2026-12-03 15:43:36 UTC  CROP  P02 P02_c01.jpg scan_box=330,162,629,249 size=700x204
2026-12-03 15:43:37 UTC  CROP  P03 P03_c01.jpg scan_box=774,167,877,248 size=700x550
2026-12-03 15:43:37 UTC  CROP  P04 P04_c01.jpg scan_box=1154,254,1304,335 size=700x378
2026-12-03 15:43:38 UTC  CROP  P05 P05_c01.jpg scan_box=318,347,425,446 size=700x648
2026-12-03 15:43:38 UTC  CROP  P05 P05_c02.jpg scan_box=1219,359,1660,436 size=700x122
2026-12-03 15:43:39 UTC  CROP  P06 P06_c01.jpg scan_box=808,398,1268,503 size=700x160
2026-12-03 15:43:39 UTC  CROP  P08 P08_c01.jpg scan_box=774,553,1231,628 size=700x115
2026-12-03 15:43:40 UTC  CROP  P10 P10_c01.jpg scan_box=1466,627,1668,706 size=700x274
2026-12-03 15:43:41 UTC  CROP  P11 P11_c01.jpg scan_box=1173,728,1511,811 size=700x172
2026-12-03 15:43:41 UTC  CROP  P12 P12_c01.jpg scan_box=1534,732,1640,797 size=700x429
2026-12-03 15:43:42 UTC  CROP  P16 P16_c01.jpg scan_box=425,1230,784,1316 size=700x168
2026-12-03 15:43:43 UTC  CROP  P17 P17_c01.jpg scan_box=332,1333,692,1415 size=700x159
2026-12-03 15:43:43 UTC  CROP  P18 P18_c01.jpg scan_box=986,1299,1366,1374 size=700x138
2026-12-03 15:43:44 UTC  CROP  P19 P19_c01.jpg scan_box=364,1442,703,1515 size=700x151
2026-12-03 15:43:44 UTC  CROP  P20 P20_c01.jpg scan_box=924,1490,1090,1573 size=700x350
2026-12-03 15:44:51 UTC  CROP  P24 P24_c01.jpg scan_box=1072,345,1663,443 size=700x116 on=G01
2026-12-03 15:44:51 UTC  CROP  P22 P22_c01.jpg scan_box=1111,1594,1210,1658 size=700x453
2026-12-03 15:44:52 UTC  CROP  P23 P23_c01.jpg scan_box=1461,1555,1557,1628 size=700x532
2026-12-03 15:46:04 UTC  READINGS  places=18 letters=33 seen_sha256=f24b7a30963d7f1b56a2669f61c5f83c1583dd3b0cbb7797fd2541d583ad41b5
2026-12-03 15:47:53 UTC  CROP  P10 P10_c02.jpg scan_box=292,775,676,856 size=700x148 on=G02
2026-12-03 15:47:54 UTC  CROP  P19 P19_c02.jpg scan_box=1443,1378,1564,1439 size=700x353 on=G03
2026-12-03 15:47:54 UTC  CROP  X01 X01_c01.jpg scan_box=334,1253,563,1326 size=700x223 on=G03
2026-12-03 15:50:28 UTC  APPLY  places=18 changed=7 page_sha256=f3ea5eac1d1b7fe6fe137715e8070322f3a8369b514b4367e12834dfd0b1a188 answers_sha256=331cf116256907f1d5c3f4c98662c716ad5b6363fa2f2473169ff10355ecbd6b unknown_commands=0
2026-12-03 15:50:29 UTC  DONE  all conditions hold
```
