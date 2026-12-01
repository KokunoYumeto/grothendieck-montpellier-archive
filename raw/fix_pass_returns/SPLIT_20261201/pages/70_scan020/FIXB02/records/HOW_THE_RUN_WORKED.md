# How the run worked: FIXB02_70_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB02_70_020

Page: cote 70, scan 20. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 47 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:24:13 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=20
2026-12-01 15:24:35 UTC  CROP  P01 P01_c01.jpg scan_box=209,15,260,82 size=533x700
2026-12-01 15:24:35 UTC  CROP  P01 P01_c02.jpg scan_box=774,82,990,169 size=700x282
2026-12-01 15:24:36 UTC  CROP  P01 P01_c03.jpg scan_box=294,171,592,249 size=700x183
2026-12-01 15:24:36 UTC  CROP  P01 P01_c04.jpg scan_box=316,244,549,307 size=700x189
2026-12-01 15:24:36 UTC  CROP  P02 P02_c01.jpg scan_box=995,354,1101,434 size=700x528
2026-12-01 15:24:36 UTC  CROP  P03 P03_c01.jpg scan_box=1177,353,1267,436 size=700x646
2026-12-01 15:24:36 UTC  CROP  P04 P04_c01.jpg scan_box=702,427,768,503 size=608x700
2026-12-01 15:24:36 UTC  CROP  P05 P05_c01.jpg scan_box=511,543,693,611 size=700x262
2026-12-01 15:24:36 UTC  CROP  P06 P06_c01.jpg scan_box=285,630,571,700 size=700x171
2026-12-01 15:24:36 UTC  CROP  P07 P07_c01.jpg scan_box=624,618,712,696 size=700x620
2026-12-01 15:24:36 UTC  CROP  P09 P09_c01.jpg scan_box=234,713,422,786 size=700x272
2026-12-01 15:24:36 UTC  CROP  P10 P10_c01.jpg scan_box=1291,697,1374,759 size=700x523
2026-12-01 15:24:36 UTC  CROP  P11 P11_c01.jpg scan_box=1140,845,1386,917 size=700x205
2026-12-01 15:24:36 UTC  CROP  P12 P12_c01.jpg scan_box=246,945,588,1023 size=700x160
2026-12-01 15:24:36 UTC  CROP  P13 P13_c01.jpg scan_box=652,929,875,997 size=700x213
2026-12-01 15:24:57 UTC  CROP  P01 P01_c05.jpg scan_box=375,90,485,170 size=700x509
2026-12-01 15:24:57 UTC  CROP  P05 P05_c02.jpg scan_box=610,539,985,607 size=700x127
2026-12-01 15:24:57 UTC  CROP  P11 P11_c02.jpg scan_box=860,860,998,925 size=700x330
2026-12-01 15:24:57 UTC  CROP  P12 P12_c02.jpg scan_box=325,945,518,1014 size=700x250
2026-12-01 15:24:57 UTC  CROP  P13 P13_c02.jpg scan_box=731,935,816,1001 size=700x544
2026-12-01 15:24:57 UTC  CROP  P15 P15_c01.jpg scan_box=392,1123,473,1174 size=700x441
2026-12-01 15:24:57 UTC  CROP  P16 P16_c01.jpg scan_box=229,1226,319,1293 size=700x521
2026-12-01 15:24:57 UTC  CROP  P17 P17_c01.jpg scan_box=546,1217,783,1290 size=700x216
2026-12-01 15:24:57 UTC  CROP  P22 P22_c01.jpg scan_box=666,1312,746,1374 size=700x542
2026-12-01 15:24:57 UTC  CROP  P23 P23_c01.jpg scan_box=846,1312,912,1401 size=519x700
2026-12-01 15:24:57 UTC  CROP  P24 P24_c01.jpg scan_box=236,1544,863,1634 size=700x100
2026-12-01 15:24:57 UTC  CROP  P24 P24_c02.jpg scan_box=859,1541,1254,1634 size=700x165
2026-12-01 15:24:57 UTC  CROP  P24 P24_c03.jpg scan_box=1240,1541,1676,1641 size=700x161
2026-12-01 15:24:57 UTC  CROP  P24 P24_c04.jpg scan_box=409,1644,976,1739 size=700x117
2026-12-01 15:24:57 UTC  CROP  P24 P24_c05.jpg scan_box=952,1641,1464,1740 size=700x135
2026-12-01 15:24:57 UTC  CROP  P24 P24_c06.jpg scan_box=1439,1641,1680,1771 size=700x378
2026-12-01 15:24:57 UTC  CROP  P24 P24_c07.jpg scan_box=409,1752,910,1892 size=700x196
2026-12-01 15:24:57 UTC  CROP  P24 P24_c08.jpg scan_box=783,1785,1264,1937 size=700x221
2026-12-01 15:24:57 UTC  CROP  P24 P24_c09.jpg scan_box=1279,1800,1681,1906 size=700x185
2026-12-01 15:24:57 UTC  CROP  P25 P25_c01.jpg scan_box=232,1953,848,2046 size=700x106
2026-12-01 15:24:57 UTC  CROP  P25 P25_c02.jpg scan_box=868,1946,1361,2051 size=700x149
2026-12-01 15:24:57 UTC  CROP  P25 P25_c03.jpg scan_box=1342,1932,1682,2086 size=700x317
2026-12-01 15:24:58 UTC  CROP  P26 P26_c01.jpg scan_box=396,2084,763,2240 size=700x298
2026-12-01 15:25:32 UTC  CROP  P17 P17_c02.jpg scan_box=645,1222,789,1285 size=700x306
2026-12-01 15:25:32 UTC  CROP  P24 P24_c10.jpg scan_box=396,1559,574,1628 size=700x271
2026-12-01 15:25:32 UTC  CROP  P24 P24_c11.jpg scan_box=588,1559,771,1629 size=700x268
2026-12-01 15:25:32 UTC  CROP  P24 P24_c12.jpg scan_box=958,1642,1069,1734 size=700x580
2026-12-01 15:25:32 UTC  CROP  P25 P25_c04.jpg scan_box=1401,1957,1681,2060 size=700x258
2026-12-01 15:25:32 UTC  CROP  P26 P26_c02.jpg scan_box=518,2114,610,2233 size=541x700
2026-12-01 15:25:32 UTC  CROP  P01 P01_c06.jpg scan_box=910,209,1005,360 size=440x700
2026-12-01 15:25:32 UTC  CROP  P05 P05_c03.jpg scan_box=610,539,687,607 size=700x618
2026-12-01 15:25:32 UTC  CROP  P03 P03_c02.jpg scan_box=1153,353,1308,438 size=700x384
2026-12-01 15:26:07 UTC  READINGS  places=20 letters=30 seen_sha256=696de1a8fab2e35ca2480a2449366eca7a39b51b0c9a33797aea0a59d60823e3
2026-12-01 15:26:29 UTC  CROP  P05 P05_c04.jpg scan_box=790,537,1035,607 size=700x200
2026-12-01 15:26:29 UTC  CROP  P13 P13_c03.jpg scan_box=635,914,957,1018 size=700x226
2026-12-01 15:26:29 UTC  CROP  P17 P17_c03.jpg scan_box=461,1207,798,1291 size=700x174
2026-12-01 15:26:30 UTC  CROP  P24 P24_c13.jpg scan_box=770,1815,840,1857 size=700x420 on=G05
2026-12-01 15:26:30 UTC  CROP  P25 P25_c05.jpg scan_box=1489,1959,1681,2042 size=700x303
2026-12-01 15:27:32 UTC  APPLY  places=20 changed=7 page_sha256=cf1e61eeccfa155a085bcb5e298ce17e930044bf5447a98635440eddb395f915 answers_sha256=d2cf5b6588b204dd7234e9144db12fcea3dd608209c93c4009be494e6bc0bd9a unknown_commands=0
2026-12-01 15:27:33 UTC  DONE  all conditions hold
2026-12-01 15:38:33 UTC  DONE  all conditions hold
```
