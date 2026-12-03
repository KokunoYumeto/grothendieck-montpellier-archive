# How the run worked: Q156x9_07_156-9_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_07_156-9_032

Page: cote 156-9, scan 32. Written by tools/done.py from out/progress.log, 2026-12-03 12:21:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 5 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 22 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:15:50 UTC  PLACES  places=27 pictures=6 his=0 placed_by_map=30
2026-12-03 12:16:50 UTC  CROP  P01 P01_c01.jpg scan_box=1050,119,1164,193 size=700x454
2026-12-03 12:16:51 UTC  CROP  P02 P02_c01.jpg scan_box=647,206,756,292 size=700x552
2026-12-03 12:16:51 UTC  CROP  P03 P03_c01.jpg scan_box=675,321,818,392 size=700x348
2026-12-03 12:16:51 UTC  CROP  P04 P04_c01.jpg scan_box=1160,317,1292,388 size=700x377
2026-12-03 12:16:51 UTC  CROP  P05 P05_c01.jpg scan_box=266,410,610,497 size=700x177
2026-12-03 12:16:51 UTC  CROP  P06 P06_c01.jpg scan_box=978,408,1238,489 size=700x218
2026-12-03 12:16:51 UTC  CROP  P07 P07_c01.jpg scan_box=434,519,653,598 size=700x253
2026-12-03 12:16:52 UTC  CROP  P09 P09_c01.jpg scan_box=1474,522,1654,601 size=700x307
2026-12-03 12:16:52 UTC  CROP  P12 P12_c01.jpg scan_box=592,730,842,813 size=700x232
2026-12-03 12:16:52 UTC  CROP  P13 P13_c01.jpg scan_box=983,732,1212,804 size=700x220
2026-12-03 12:16:52 UTC  CROP  P14 P14_c01.jpg scan_box=281,843,391,889 size=700x293
2026-12-03 12:16:52 UTC  CROP  P15 P15_c01.jpg scan_box=589,814,662,865 size=700x489
2026-12-03 12:16:52 UTC  CROP  P16 P16_c01.jpg scan_box=605,949,967,1096 size=700x284
2026-12-03 12:16:52 UTC  CROP  P17 P17_c01.jpg scan_box=1136,990,1404,1064 size=700x193
2026-12-03 12:16:53 UTC  CROP  P18 P18_c01.jpg scan_box=1431,975,1633,1050 size=700x260
2026-12-03 12:16:53 UTC  CROP  P20 P20_c01.jpg scan_box=1388,1140,1681,1219 size=700x189
2026-12-03 12:16:53 UTC  CROP  P21 P21_c01.jpg scan_box=290,1258,421,1361 size=700x550
2026-12-03 12:16:53 UTC  CROP  P23 P23_c01.jpg scan_box=765,1478,986,1570 size=700x291
2026-12-03 12:16:53 UTC  CROP  P24 P24_c01.jpg scan_box=942,1665,1015,1707 size=700x403
2026-12-03 12:16:53 UTC  CROP  P25 P25_c01.jpg scan_box=1351,1683,1522,1732 size=700x201
2026-12-03 12:16:54 UTC  CROP  P26 P26_c01.jpg scan_box=476,1750,755,1824 size=700x186
2026-12-03 12:16:54 UTC  CROP  P27 P27_c01.jpg scan_box=827,1746,1402,1806 size=700x73
2026-12-03 12:16:54 UTC  CROP  P28 P28_c01.jpg scan_box=609,1958,769,2174 size=519x700 on=page.jpg
2026-12-03 12:16:54 UTC  CROP  P29 P29_c01.jpg scan_box=844,1982,1228,2190 size=700x379 on=page.jpg
2026-12-03 12:16:54 UTC  CROP  P30 P30_c01.jpg scan_box=1250,2256,1401,2326 size=700x325
2026-12-03 12:16:54 UTC  CROP  P31 P31_c01.jpg scan_box=1252,2251,1625,2330 size=700x148
2026-12-03 12:16:54 UTC  CROP  P32 P32_c01.jpg scan_box=1406,2164,1534,2243 size=700x432
2026-12-03 12:17:47 UTC  CROP  P31 P31_c02.jpg scan_box=1371,2152,1588,2263 size=700x358
2026-12-03 12:17:47 UTC  CROP  P32 P32_c02.jpg scan_box=1532,2259,1632,2324 size=700x455
2026-12-03 12:17:47 UTC  CROP  P29 P29_c02.jpg scan_box=219,1810,1590,1986 size=700x90 on=page.jpg
2026-12-03 12:18:39 UTC  READINGS  places=27 letters=54 seen_sha256=ac8a70e6d99de77d79eebc750b473cc672f71d86f291335846af58dd7362f5b4
2026-12-03 12:20:10 UTC  CROP  P29 P29_c03.jpg scan_box=838,2165,1033,2231 size=700x237
2026-12-03 12:21:54 UTC  APPLY  places=27 changed=11 page_sha256=b05d5ffe9aef85d02af86e23f5280216fae514f46fda8ba5273d9da292211597 answers_sha256=24eb7afba1f1d46df4a3e9b6d903b6bcc481a2a5302e16d9eaeca58b565543b3 unknown_commands=0
2026-12-03 12:21:54 UTC  DONE  all conditions hold
```
