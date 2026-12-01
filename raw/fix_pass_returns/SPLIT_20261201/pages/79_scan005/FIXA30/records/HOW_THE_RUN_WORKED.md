# How the run worked: FIXA30_79_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA30_79_005

Page: cote 79, scan 5. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:09:10 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=12
2026-12-01 15:09:32 UTC  CROP  P01 P01_c01.jpg scan_box=857,63,984,170 size=700x590
2026-12-01 15:09:32 UTC  CROP  P02 P02_c01.jpg scan_box=1019,23,1348,154 size=700x279
2026-12-01 15:09:32 UTC  CROP  P03 P03_c01.jpg scan_box=1138,81,1221,155 size=700x624
2026-12-01 15:09:32 UTC  CROP  P04 P04_c01.jpg scan_box=461,260,583,357 size=700x557
2026-12-01 15:09:32 UTC  CROP  P05 P05_c01.jpg scan_box=610,359,827,478 size=700x384
2026-12-01 15:09:32 UTC  CROP  P05 P05_c02.jpg scan_box=938,338,1127,473 size=700x500
2026-12-01 15:09:32 UTC  CROP  P05 P05_c03.jpg scan_box=1350,350,1477,478 size=695x700
2026-12-01 15:09:32 UTC  CROP  P07 P07_c01.jpg scan_box=469,660,605,775 size=700x592
2026-12-01 15:09:32 UTC  CROP  P08 P08_c01.jpg scan_box=582,763,753,871 size=700x442
2026-12-01 15:09:32 UTC  CROP  P08 P08_c02.jpg scan_box=1021,776,1213,907 size=700x478
2026-12-01 15:09:32 UTC  CROP  P10 P10_c01.jpg scan_box=742,1134,945,1254 size=700x414
2026-12-01 15:09:33 UTC  CROP  P10 P10_c02.jpg scan_box=1083,1131,1216,1208 size=700x405
2026-12-01 15:09:33 UTC  CROP  P10 P10_c03.jpg scan_box=1354,1110,1529,1229 size=700x476
2026-12-01 15:09:33 UTC  CROP  P12 P12_c01.jpg scan_box=484,1394,591,1489 size=700x621
2026-12-01 15:09:33 UTC  CROP  P12 P12_c02.jpg scan_box=604,1382,1049,1500 size=700x186
2026-12-01 15:09:33 UTC  CROP  P12 P12_c03.jpg scan_box=623,1524,837,1595 size=700x232
2026-12-01 15:09:33 UTC  CROP  P14 P14_c01.jpg scan_box=1006,1865,1250,1981 size=700x333
2026-12-01 15:09:33 UTC  CROP  P14 P14_c02.jpg scan_box=1267,2047,1536,2114 size=700x174
2026-12-01 15:09:33 UTC  CROP  P15 P15_c01.jpg scan_box=1052,2115,1323,2198 size=700x214
2026-12-01 15:09:33 UTC  CROP  P16 P16_c01.jpg scan_box=1363,2115,1631,2197 size=700x214
2026-12-01 15:09:33 UTC  CROP  P16 P16_c02.jpg scan_box=263,2218,668,2296 size=700x135
2026-12-01 15:09:33 UTC  CROP  P16 P16_c03.jpg scan_box=644,2231,1076,2341 size=700x178
2026-12-01 15:09:58 UTC  READINGS  places=12 letters=17 seen_sha256=aba413279e42a56ab948be737f0f0e1962149654c128a16a7d6b6cb00de056d4
2026-12-01 15:10:24 UTC  CROP  P08 P08_c03.jpg scan_box=590,769,674,856 size=676x700
2026-12-01 15:10:24 UTC  CROP  P16 P16_c04.jpg scan_box=1371,2125,1488,2193 size=700x407
2026-12-01 15:10:24 UTC  CROP  P05 P05_c04.jpg scan_box=1364,429,1410,474 size=700x685
2026-12-01 15:11:09 UTC  APPLY  places=12 changed=2 page_sha256=cac67778d950a04e751f4c1c3a6075b8a968e25ea90f2ba82ef96ee7d9e61b6d answers_sha256=265b0f36333ce9e9b9634edc2c0e948e8601d6f97cbd532215781daf9855e408 unknown_commands=0
2026-12-01 15:11:10 UTC  DONE  all conditions hold
2026-12-01 15:39:46 UTC  DONE  all conditions hold
```
