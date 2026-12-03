# How the run worked: Q29_12_29_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_12_29_071

Page: cote 29, scan 71. Written by tools/done.py from out/progress.log, 2026-12-03 15:48:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:16 UTC  PLACES  places=25 pictures=8 his=5 placed_by_map=26
2026-12-03 15:33:00 UTC  CROP  P01 P01_c01.jpg scan_box=1304,75,1634,197 size=700x259
2026-12-03 15:33:00 UTC  CROP  P03 P03_c01.jpg scan_box=471,237,773,375 size=700x320
2026-12-03 15:33:00 UTC  CROP  P05 P05_c01.jpg scan_box=243,513,375,586 size=700x387
2026-12-03 15:33:01 UTC  CROP  P07 P07_c01.jpg scan_box=278,989,783,1062 size=700x101
2026-12-03 15:33:01 UTC  CROP  P10 P10_c01.jpg scan_box=309,1290,484,1364 size=700x296
2026-12-03 15:33:01 UTC  CROP  P12 P12_c01.jpg scan_box=744,1441,915,1543 size=700x418
2026-12-03 15:33:02 UTC  CROP  P12 P12_c02.jpg scan_box=810,1490,1057,1595 size=700x298
2026-12-03 15:33:02 UTC  CROP  P13 P13_c01.jpg scan_box=1415,1618,1578,1695 size=700x331
2026-12-03 15:33:02 UTC  CROP  P15 P15_c01.jpg scan_box=1465,1704,1671,1770 size=700x224
2026-12-03 15:33:02 UTC  CROP  P16 P16_c01.jpg scan_box=651,1770,912,1846 size=700x204
2026-12-03 15:33:03 UTC  CROP  P18 P18_c01.jpg scan_box=1344,1770,1541,1840 size=700x249
2026-12-03 15:33:03 UTC  CROP  P19 P19_c01.jpg scan_box=523,1862,691,1918 size=700x233
2026-12-03 15:33:03 UTC  CROP  P20 P20_c01.jpg scan_box=1244,1822,1455,1918 size=700x318
2026-12-03 15:33:03 UTC  CROP  P21 P21_c01.jpg scan_box=1433,1878,1550,1942 size=700x383
2026-12-03 15:33:04 UTC  CROP  P22 P22_c01.jpg scan_box=423,1937,730,1998 size=700x139
2026-12-03 15:33:04 UTC  CROP  P23 P23_c01.jpg scan_box=1079,1940,1309,2011 size=700x216
2026-12-03 15:33:04 UTC  CROP  P24 P24_c01.jpg scan_box=474,2019,730,2083 size=700x175
2026-12-03 15:33:04 UTC  CROP  P25 P25_c01.jpg scan_box=726,1991,995,2063 size=700x187
2026-12-03 15:33:04 UTC  CROP  P26 P26_c01.jpg scan_box=216,2068,449,2123 size=700x165 on=M02
2026-12-03 15:33:05 UTC  CROP  P27 P27_c01.jpg scan_box=28,160,220,267 size=700x390 on=G01
2026-12-03 15:33:05 UTC  CROP  P29 P29_c01.jpg scan_box=21,157,221,260 size=700x360 on=G01
2026-12-03 15:33:05 UTC  CROP  P30 P30_c01.jpg scan_box=44,330,384,539 size=700x430 on=M01
2026-12-03 15:33:05 UTC  CROP  P31 P31_c01.jpg scan_box=27,510,406,774 size=700x488 on=M01
2026-12-03 15:33:06 UTC  CROP  P32 P32_c01.jpg scan_box=18,1845,354,1990 size=700x302
2026-12-03 15:33:06 UTC  CROP  P33 P33_c01.jpg scan_box=43,1975,336,2081 size=700x253
2026-12-03 15:35:39 UTC  READINGS  places=25 letters=48 seen_sha256=35a14fe1bd5a41dbd6a6127cdd708446c95ecd7d4a758e90ff3af92480406ffa
2026-12-03 15:38:27 UTC  CROP  P10 P10_c02.jpg scan_box=483,1289,580,1357 size=700x491
2026-12-03 15:38:28 UTC  CROP  P31 P31_c02.jpg scan_box=23,648,367,806 size=700x322 on=G02
2026-12-03 15:38:28 UTC  CROP  P33 P33_c02.jpg scan_box=11,2029,279,2093 size=700x167
2026-12-03 15:41:57 UTC  APPLY  places=25 changed=10 page_sha256=407489ca6fb266a32d86f0af2be082271ff0989f43baebd1762d8a409c9d5ece answers_sha256=3f0d6233381bbb47d8ae5c8ae79f7aa14c66629288d10147f07ff7fc9029b4ad unknown_commands=0
2026-12-03 15:41:57 UTC  DONE  all conditions hold
2026-12-03 15:48:19 UTC  DONE  all conditions hold
```
