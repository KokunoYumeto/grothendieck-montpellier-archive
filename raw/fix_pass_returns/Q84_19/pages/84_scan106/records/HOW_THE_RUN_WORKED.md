# How the run worked: Q84_19_84_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_19_84_106

Page: cote 84, scan 106. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:01:48 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=20
2026-12-02 12:03:47 UTC  CROP  P01 P01_c01.jpg scan_box=1336,181,1557,314 size=700x421
2026-12-02 12:03:48 UTC  CROP  P01 P01_c02.jpg scan_box=854,184,1234,297 size=700x208
2026-12-02 12:03:48 UTC  CROP  P02 P02_c01.jpg scan_box=544,311,800,424 size=700x309
2026-12-02 12:03:48 UTC  CROP  P02 P02_c02.jpg scan_box=932,311,1341,423 size=700x192
2026-12-02 12:03:49 UTC  CROP  P04 P04_c01.jpg scan_box=535,598,827,709 size=700x266
2026-12-02 12:03:49 UTC  CROP  P05 P05_c01.jpg scan_box=425,740,997,824 size=700x103
2026-12-02 12:03:49 UTC  CROP  P06 P06_c01.jpg scan_box=1136,690,1505,791 size=700x192
2026-12-02 12:03:49 UTC  CROP  P07 P07_c01.jpg scan_box=544,778,765,893 size=700x364
2026-12-02 12:03:50 UTC  CROP  P08 P08_c01.jpg scan_box=675,883,889,988 size=700x343
2026-12-02 12:03:50 UTC  CROP  P08 P08_c02.jpg scan_box=1014,864,1254,971 size=700x312
2026-12-02 12:03:50 UTC  CROP  P08 P08_c03.jpg scan_box=1334,843,1549,945 size=700x332
2026-12-02 12:03:51 UTC  CROP  P09 P09_c01.jpg scan_box=1234,1218,1621,1356 size=700x250 on=G03
2026-12-02 12:03:51 UTC  CROP  P10 P10_c01.jpg scan_box=253,1483,604,1577 size=700x187
2026-12-02 12:03:51 UTC  CROP  P12 P12_c01.jpg scan_box=1322,1515,1669,1649 size=700x270
2026-12-02 12:03:52 UTC  CROP  P13 P13_c01.jpg scan_box=254,1895,465,1975 size=700x265
2026-12-02 12:03:52 UTC  CROP  P14 P14_c01.jpg scan_box=788,1825,1159,1912 size=700x164
2026-12-02 12:03:52 UTC  CROP  P14 P14_c02.jpg scan_box=1187,1808,1550,1900 size=700x177
2026-12-02 12:03:53 UTC  CROP  P15 P15_c01.jpg scan_box=259,1945,496,2101 size=700x461
2026-12-02 12:03:53 UTC  CROP  P16 P16_c01.jpg scan_box=434,1996,678,2104 size=700x310 on=G04
2026-12-02 12:03:53 UTC  CROP  P17 P17_c01.jpg scan_box=557,2081,833,2153 size=700x183 on=G04
2026-12-02 12:03:54 UTC  CROP  P17 P17_c02.jpg scan_box=739,2001,1232,2075 size=700x105 on=G04
2026-12-02 12:03:54 UTC  CROP  P18 P18_c01.jpg scan_box=451,2148,663,2216 size=700x225
2026-12-02 12:03:54 UTC  CROP  P19 P19_c01.jpg scan_box=884,2132,994,2190 size=700x369
2026-12-02 12:03:55 UTC  CROP  P20 P20_c01.jpg scan_box=997,2164,1267,2328 size=700x425
2026-12-02 12:03:55 UTC  CROP  P21 P21_c01.jpg scan_box=26,816,492,1264 size=700x673 on=G02
2026-12-02 12:12:23 UTC  CROP  P02 P02_c03.jpg scan_box=989,356,1093,422 size=700x444
2026-12-02 12:12:23 UTC  CROP  P21 P21_c02.jpg scan_box=121,1076,261,1207 size=700x655 on=G02
2026-12-02 12:13:14 UTC  READINGS  places=18 letters=34 seen_sha256=030f7f02ed7b3d29bdddf9384693f3a2d5a6975477218593e8548be06bc489de
2026-12-02 12:15:01 UTC  APPLY  places=18 changed=9 page_sha256=80a7922fa5c657ee0d88d6d64f23ed3d442b00fe77321c5402174e0d87a7aed4 answers_sha256=3f72b2014d767a68096d1a10fcfaa56095402ff4dd0848cc9be94832831ec37f unknown_commands=1
2026-12-02 12:15:01 UTC  DONE  all conditions hold
2026-12-02 12:17:45 UTC  DONE  all conditions hold
```
