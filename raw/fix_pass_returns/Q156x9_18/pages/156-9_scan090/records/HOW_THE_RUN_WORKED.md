# How the run worked: Q156x9_18_156-9_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_18_156-9_090

Page: cote 156-9, scan 90. Written by tools/done.py from out/progress.log, 2026-12-03 15:23:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 19 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 20 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:06:52 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=28
2026-12-03 15:08:09 UTC  CROP  P01 P01_c01.jpg scan_box=344,101,454,189 size=700x560
2026-12-03 15:08:09 UTC  CROP  P02 P02_c01.jpg scan_box=832,113,936,170 size=700x384
2026-12-03 15:08:09 UTC  CROP  P03 P03_c01.jpg scan_box=248,183,341,272 size=700x670
2026-12-03 15:08:10 UTC  CROP  P04 P04_c01.jpg scan_box=348,202,470,272 size=700x402
2026-12-03 15:08:10 UTC  CROP  P05 P05_c01.jpg scan_box=663,195,783,270 size=700x438
2026-12-03 15:08:10 UTC  CROP  P08 P08_c01.jpg scan_box=441,458,823,565 size=700x196
2026-12-03 15:08:10 UTC  CROP  P09 P09_c01.jpg scan_box=468,621,880,816 size=700x331
2026-12-03 15:08:10 UTC  CROP  P09 P09_c02.jpg scan_box=989,624,1515,807 size=700x244
2026-12-03 15:08:11 UTC  CROP  P10 P10_c01.jpg scan_box=282,792,609,946 size=700x330
2026-12-03 15:08:11 UTC  CROP  P11 P11_c01.jpg scan_box=421,936,767,1023 size=700x176
2026-12-03 15:08:11 UTC  CROP  P12 P12_c01.jpg scan_box=566,1002,1305,1125 size=700x117
2026-12-03 15:08:11 UTC  CROP  P13 P13_c01.jpg scan_box=438,1115,909,1211 size=700x143
2026-12-03 15:08:11 UTC  CROP  P14 P14_c01.jpg scan_box=573,1189,1395,1312 size=700x105
2026-12-03 15:08:11 UTC  CROP  P15 P15_c01.jpg scan_box=852,1301,1267,1426 size=700x211
2026-12-03 15:08:12 UTC  CROP  P15 P15_c02.jpg scan_box=1279,1286,1554,1399 size=700x288
2026-12-03 15:08:12 UTC  CROP  P16 P16_c01.jpg scan_box=580,1405,1157,1507 size=700x124
2026-12-03 15:08:12 UTC  CROP  P16 P16_c02.jpg scan_box=587,1501,1201,1606 size=700x120
2026-12-03 15:08:12 UTC  CROP  P17 P17_c01.jpg scan_box=268,1610,354,1702 size=654x700
2026-12-03 15:08:12 UTC  CROP  P18 P18_c01.jpg scan_box=549,1629,713,1706 size=700x329
2026-12-03 15:08:12 UTC  CROP  P19 P19_c01.jpg scan_box=453,1697,970,1812 size=700x156
2026-12-03 15:08:13 UTC  CROP  P19 P19_c02.jpg scan_box=1148,1672,1506,1777 size=700x205
2026-12-03 15:08:13 UTC  CROP  P20 P20_c01.jpg scan_box=478,1775,912,1927 size=700x245
2026-12-03 15:08:13 UTC  CROP  P21 P21_c01.jpg scan_box=890,1786,1331,1908 size=700x194
2026-12-03 15:08:13 UTC  CROP  P22 P22_c01.jpg scan_box=373,1823,763,1925 size=700x183
2026-12-03 15:08:13 UTC  CROP  P23 P23_c01.jpg scan_box=418,1860,913,1951 size=700x129
2026-12-03 15:08:13 UTC  CROP  P24 P24_c01.jpg scan_box=293,1909,420,2003 size=700x518
2026-12-03 15:08:14 UTC  CROP  P25 P25_c01.jpg scan_box=585,2063,708,2115 size=700x296
2026-12-03 15:08:14 UTC  CROP  P26 P26_c01.jpg scan_box=714,2006,1077,2150 size=700x278
2026-12-03 15:08:14 UTC  CROP  P27 P27_c01.jpg scan_box=608,2148,930,2239 size=700x198
2026-12-03 15:08:14 UTC  CROP  P28 P28_c01.jpg scan_box=700,2261,1239,2338 size=700x100
2026-12-03 15:08:14 UTC  CROP  P29 P29_c01.jpg scan_box=0,1603,595,2186 size=700x686 on=page.jpg
2026-12-03 15:08:15 UTC  CROP  P30 P30_c01.jpg scan_box=39,2049,315,2329 size=690x700 on=page.jpg
2026-12-03 15:09:32 UTC  CROP  P16 P16_c03.jpg scan_box=904,1415,1038,1506 size=700x475
2026-12-03 15:09:32 UTC  CROP  P20 P20_c02.jpg scan_box=772,1756,1425,1826 size=700x75
2026-12-03 15:09:33 UTC  CROP  P29 P29_c02.jpg scan_box=279,1870,379,1982 size=625x700 on=page.jpg
2026-12-03 15:09:50 UTC  CROP  P29 P29_c03.jpg scan_box=271,1786,367,1874 size=700x642 on=page.jpg
2026-12-03 15:10:44 UTC  READINGS  places=28 letters=55 seen_sha256=e09155b45a26c00d8d110b88434ef634e37c6cf05c721e85a76cf83ef19366ae
2026-12-03 15:15:59 UTC  APPLY  places=28 changed=21 page_sha256=507eac4cc2df647cebfead55adeee3597da0b194fe017cf50b98bbbd0333153e answers_sha256=e4b74adcafae99826ea638f30f4251ae37cba1962486756b6bd99bb83554eb99 unknown_commands=0
2026-12-03 15:15:59 UTC  DONE  all conditions hold
2026-12-03 15:23:24 UTC  DONE  all conditions hold
```
