# How the run worked: Q156x7_03_156-7_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_03_156-7_021

Page: cote 156-7, scan 21. Written by tools/done.py from out/progress.log, 2026-12-03 11:53:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 10 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:48:28 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=25
2026-12-03 11:49:35 UTC  CROP  P02 P02_c01.jpg scan_box=885,300,996,387 size=700x549
2026-12-03 11:49:35 UTC  CROP  P03 P03_c01.jpg scan_box=1153,305,1237,376 size=700x592
2026-12-03 11:49:35 UTC  CROP  P05 P05_c01.jpg scan_box=646,585,895,675 size=700x253
2026-12-03 11:49:36 UTC  CROP  P06 P06_c01.jpg scan_box=874,685,1053,772 size=700x340
2026-12-03 11:49:36 UTC  CROP  P07 P07_c01.jpg scan_box=533,797,656,878 size=700x461
2026-12-03 11:49:36 UTC  CROP  P07 P07_c02.jpg scan_box=902,776,1021,851 size=700x441
2026-12-03 11:49:36 UTC  CROP  P08 P08_c01.jpg scan_box=325,903,630,1000 size=700x223
2026-12-03 11:49:36 UTC  CROP  P09 P09_c01.jpg scan_box=928,1030,1613,1155 size=700x128
2026-12-03 11:49:36 UTC  CROP  P11 P11_c01.jpg scan_box=1224,1451,1485,1540 size=700x239
2026-12-03 11:49:36 UTC  CROP  P14 P14_c01.jpg scan_box=513,1644,666,1727 size=700x380
2026-12-03 11:49:37 UTC  CROP  P15 P15_c01.jpg scan_box=1001,1609,1429,1702 size=700x152
2026-12-03 11:49:37 UTC  CROP  P16 P16_c01.jpg scan_box=977,1679,1325,1773 size=700x189
2026-12-03 11:49:37 UTC  CROP  P17 P17_c01.jpg scan_box=995,1763,1248,1898 size=700x374
2026-12-03 11:49:37 UTC  CROP  P18 P18_c01.jpg scan_box=671,1916,851,1995 size=700x307
2026-12-03 11:49:37 UTC  CROP  P19 P19_c01.jpg scan_box=885,1885,1063,1995 size=700x433
2026-12-03 11:49:37 UTC  CROP  P21 P21_c01.jpg scan_box=669,2069,933,2155 size=700x228
2026-12-03 11:49:37 UTC  CROP  P22 P22_c01.jpg scan_box=326,2162,574,2241 size=700x223
2026-12-03 11:49:38 UTC  CROP  P25 P25_c01.jpg scan_box=789,2200,1005,2280 size=700x259
2026-12-03 11:49:38 UTC  CROP  P25 P25_c02.jpg scan_box=1210,2179,1439,2258 size=700x241
2026-12-03 11:49:38 UTC  CROP  P27 P27_c01.jpg scan_box=121,491,546,622 size=700x216 on=G01
2026-12-03 11:49:38 UTC  CROP  P28 P28_c01.jpg scan_box=22,705,268,919 size=700x609
2026-12-03 11:49:38 UTC  CROP  P29 P29_c01.jpg scan_box=19,1904,308,2201 size=681x700 on=G05
2026-12-03 11:50:17 UTC  CROP  P27 P27_c02.jpg scan_box=468,520,886,610 size=700x151 on=G01
2026-12-03 11:50:18 UTC  CROP  P25 P25_c03.jpg scan_box=1006,2183,1193,2272 size=700x333
2026-12-03 11:50:18 UTC  CROP  P06 P06_c02.jpg scan_box=1078,678,1270,755 size=700x281
2026-12-03 11:50:18 UTC  CROP  P15 P15_c02.jpg scan_box=690,1639,1016,1721 size=700x176
2026-12-03 11:50:18 UTC  CROP  P13 P13_c01.jpg scan_box=294,1692,342,1854 size=207x700
2026-12-03 11:50:57 UTC  READINGS  places=25 letters=48 seen_sha256=a435f1f8cb0b23dd0cb54537ced55a49eefdf4799fe94718a918ae15b7bf7470
2026-12-03 11:53:22 UTC  APPLY  places=25 changed=11 page_sha256=325f781f6df231dd22f95f70ceff388a9f80022f8ea197f6b9d69b68f77e05bb answers_sha256=e3b99434cffed00980418c48cc6f267b4c127e22eb31e60fb7f754715e6541b4 unknown_commands=0
2026-12-03 11:53:22 UTC  DONE  all conditions hold
```
