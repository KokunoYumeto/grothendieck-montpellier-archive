# How the run worked: Q156x2_01_156-2_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x2_01_156-2_005

Page: cote 156-2, scan 5. Written by tools/done.py from out/progress.log, 2026-12-03 12:14:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:05:57 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=14
2026-12-03 12:06:52 UTC  CROP  P01 P01_c01.jpg scan_box=271,62,471,207 size=700x508
2026-12-03 12:06:52 UTC  CROP  P04 P04_c01.jpg scan_box=1006,433,1659,615 size=700x195
2026-12-03 12:06:52 UTC  CROP  P05 P05_c01.jpg scan_box=321,597,1002,839 size=700x249
2026-12-03 12:06:53 UTC  CROP  P06 P06_c01.jpg scan_box=1230,889,1653,1023 size=700x222
2026-12-03 12:06:53 UTC  CROP  P07 P07_c01.jpg scan_box=1436,834,1660,966 size=700x412
2026-12-03 12:06:53 UTC  CROP  P08 P08_c01.jpg scan_box=443,1154,706,1307 size=700x407
2026-12-03 12:06:53 UTC  CROP  P08 P08_c02.jpg scan_box=881,1143,1221,1306 size=700x336
2026-12-03 12:06:53 UTC  CROP  P09 P09_c01.jpg scan_box=589,1380,965,1546 size=700x309
2026-12-03 12:06:53 UTC  CROP  P09 P09_c02.jpg scan_box=1184,1335,1595,1502 size=700x284
2026-12-03 12:06:54 UTC  CROP  P10 P10_c01.jpg scan_box=328,1549,566,1673 size=700x365
2026-12-03 12:06:54 UTC  CROP  P11 P11_c01.jpg scan_box=705,1538,1045,1725 size=700x385
2026-12-03 12:06:54 UTC  CROP  P11 P11_c02.jpg scan_box=1254,1528,1604,1703 size=700x350
2026-12-03 12:06:54 UTC  CROP  P12 P12_c01.jpg scan_box=293,1850,494,1950 size=700x348
2026-12-03 12:06:54 UTC  CROP  P13 P13_c01.jpg scan_box=579,1831,777,1940 size=700x385
2026-12-03 12:06:54 UTC  CROP  P14 P14_c01.jpg scan_box=991,2023,1310,2214 size=700x419
2026-12-03 12:06:54 UTC  CROP  P15 P15_c01.jpg scan_box=3,15,386,477 size=580x700 on=page.jpg
2026-12-03 12:06:55 UTC  CROP  P16 P16_c01.jpg scan_box=11,1113,681,1738 size=700x653 on=page.jpg
2026-12-03 12:06:55 UTC  CROP  P17 P17_c01.jpg scan_box=7,1678,494,2188 size=668x700 on=page.jpg
2026-12-03 12:08:23 UTC  READINGS  places=16 letters=32 seen_sha256=de16f0f579b66ee9e7da24eafc72683d9e9ac6960ac334a879365efef180a727
2026-12-03 12:09:15 UTC  CROP  P15 P15_c02.jpg scan_box=5,162,215,484 size=457x700 on=G01
2026-12-03 12:09:15 UTC  CROP  P17 P17_c02.jpg scan_box=39,1324,506,1819 size=660x700 on=G03
2026-12-03 12:12:04 UTC  CROP  X01 X01_c01.jpg scan_box=235,2164,725,2303 size=700x199 on=page.jpg
2026-12-03 12:12:04 UTC  CROP  X02 X02_c01.jpg scan_box=283,882,484,1012 size=700x453 on=G02
2026-12-03 12:14:10 UTC  APPLY  places=16 changed=11 page_sha256=53048d9fcc4800d1b1ffa01663b1022e61807f7c106fe66d3bc632fa36a7997d answers_sha256=da7510edb94acd34f46888b8b079ee2b8d638aa52ef15c2b888ae06ba7e1e119 unknown_commands=0
2026-12-03 12:14:10 UTC  DONE  all conditions hold
```
