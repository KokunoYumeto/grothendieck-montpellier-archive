# How the run worked: FIXA65_83_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA65_83_081

Page: cote 83, scan 81. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:12:44 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=14
2026-12-01 15:13:07 UTC  CROP  P01 P01_c01.jpg scan_box=678,19,946,107 size=700x230
2026-12-01 15:13:07 UTC  CROP  P02 P02_c01.jpg scan_box=1497,24,1607,89 size=700x414
2026-12-01 15:13:07 UTC  CROP  P03 P03_c01.jpg scan_box=1131,190,1335,279 size=700x305
2026-12-01 15:13:07 UTC  CROP  P04 P04_c01.jpg scan_box=692,351,894,421 size=700x243
2026-12-01 15:13:07 UTC  CROP  P04 P04_c02.jpg scan_box=705,428,927,493 size=700x205
2026-12-01 15:13:07 UTC  CROP  P05 P05_c01.jpg scan_box=528,644,615,703 size=700x475
2026-12-01 15:13:07 UTC  CROP  P05 P05_c02.jpg scan_box=1034,634,1155,707 size=700x422
2026-12-01 15:13:07 UTC  CROP  P06 P06_c01.jpg scan_box=423,849,648,914 size=700x202
2026-12-01 15:13:07 UTC  CROP  P07 P07_c01.jpg scan_box=732,984,961,1089 size=700x321
2026-12-01 15:13:07 UTC  CROP  P10 P10_c01.jpg scan_box=406,1544,752,1611 size=700x136
2026-12-01 15:13:08 UTC  CROP  P11 P11_c01.jpg scan_box=789,1628,1170,1709 size=700x149
2026-12-01 15:13:08 UTC  CROP  P13 P13_c01.jpg scan_box=352,1731,932,1915 size=700x222
2026-12-01 15:13:08 UTC  CROP  P13 P13_c02.jpg scan_box=208,1929,931,2019 size=700x87
2026-12-01 15:13:08 UTC  CROP  P14 P14_c01.jpg scan_box=662,2112,865,2201 size=700x307
2026-12-01 15:13:08 UTC  CROP  P14 P14_c02.jpg scan_box=867,2118,1067,2198 size=700x280
2026-12-01 15:13:08 UTC  CROP  P16 P16_c01.jpg scan_box=1143,2223,1361,2278 size=700x177
2026-12-01 15:13:08 UTC  CROP  P17 P17_c01.jpg scan_box=720,2265,827,2326 size=700x399
2026-12-01 15:13:08 UTC  CROP  P18 P18_c01.jpg scan_box=965,2304,1060,2344 size=700x295
2026-12-01 15:13:08 UTC  CROP  P18 P18_c02.jpg scan_box=1078,2315,1222,2347 size=700x156
2026-12-01 15:13:36 UTC  READINGS  places=14 letters=26 seen_sha256=f9ee7edafaee66f9b3eb73f29d8afe5447f3eb12aad75096b432b466ec2b2d0a
2026-12-01 15:13:59 UTC  CROP  P05 P05_c03.jpg scan_box=854,638,1176,713 size=700x163
2026-12-01 15:13:59 UTC  CROP  P07 P07_c02.jpg scan_box=741,1004,824,1096 size=632x700
2026-12-01 15:13:59 UTC  CROP  P17 P17_c02.jpg scan_box=366,2265,581,2323 size=700x189 on=G05
2026-12-01 15:13:59 UTC  CROP  P13 P13_c03.jpg scan_box=1179,1718,1560,1795 size=700x141 on=G04
2026-12-01 15:14:00 UTC  CROP  P13 P13_c04.jpg scan_box=1269,1907,1472,1989 size=700x283 on=G04
2026-12-01 15:14:50 UTC  APPLY  places=14 changed=3 page_sha256=d4866cfc99eba22554a6376b29ec44901f7ce552dfc9e2cd5d6f2c817b94fb8b answers_sha256=f3d494ec0f8c84c5be199fbca578a9cfb5ab113097edd617e0c970d9e1d92c6f unknown_commands=0
2026-12-01 15:14:50 UTC  DONE  all conditions hold
2026-12-01 15:38:52 UTC  DONE  all conditions hold
```
