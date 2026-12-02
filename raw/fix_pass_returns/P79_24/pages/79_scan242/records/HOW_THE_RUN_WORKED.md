# How the run worked: P79_24_79_242

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_24_79_242

Page: cote 79, scan 242. Written by tools/done.py from out/progress.log, 2026-12-02 08:23:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:12:33 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=22
2026-12-02 08:13:50 UTC  CROP  P01 P01_c01.jpg scan_box=422,162,633,239 size=700x255
2026-12-02 08:13:50 UTC  CROP  P02 P02_c01.jpg scan_box=1362,375,1506,465 size=700x437
2026-12-02 08:13:50 UTC  CROP  P03 P03_c01.jpg scan_box=523,530,735,644 size=700x376
2026-12-02 08:13:51 UTC  CROP  P03 P03_c02.jpg scan_box=771,525,992,632 size=700x339
2026-12-02 08:13:51 UTC  CROP  P06 P06_c01.jpg scan_box=1030,670,1280,766 size=700x269
2026-12-02 08:13:51 UTC  CROP  P07 P07_c01.jpg scan_box=142,918,394,971 size=700x147
2026-12-02 08:13:51 UTC  CROP  P08 P08_c01.jpg scan_box=319,941,421,1013 size=700x494
2026-12-02 08:13:51 UTC  CROP  P09 P09_c01.jpg scan_box=421,934,502,1029 size=597x700
2026-12-02 08:13:51 UTC  CROP  P10 P10_c01.jpg scan_box=518,905,682,1009 size=700x444
2026-12-02 08:13:52 UTC  CROP  P11 P11_c01.jpg scan_box=1103,961,1310,1060 size=700x335
2026-12-02 08:13:52 UTC  CROP  P12 P12_c01.jpg scan_box=1238,998,1367,1095 size=700x526
2026-12-02 08:13:52 UTC  CROP  P12 P12_c02.jpg scan_box=1367,999,1499,1112 size=700x599
2026-12-02 08:13:52 UTC  CROP  P12 P12_c03.jpg scan_box=1530,1005,1665,1121 size=700x601
2026-12-02 08:13:52 UTC  CROP  P13 P13_c01.jpg scan_box=811,1132,1091,1334 size=700x505
2026-12-02 08:14:43 UTC  CROP  P14 P14_c01.jpg scan_box=975,1308,1423,1403 size=700x148
2026-12-02 08:14:43 UTC  CROP  P16 P16_c01.jpg scan_box=286,1434,741,1506 size=700x111
2026-12-02 08:14:43 UTC  CROP  P18 P18_c01.jpg scan_box=617,1454,777,1567 size=700x494
2026-12-02 08:14:43 UTC  CROP  P18 P18_c02.jpg scan_box=763,1459,1133,1579 size=700x227
2026-12-02 08:14:43 UTC  CROP  P19 P19_c01.jpg scan_box=281,1675,767,1795 size=700x173
2026-12-02 08:14:43 UTC  CROP  P20 P20_c01.jpg scan_box=1255,1953,1643,2113 size=700x289
2026-12-02 08:14:44 UTC  CROP  P21 P21_c01.jpg scan_box=724,1998,968,2172 size=700x499
2026-12-02 08:14:44 UTC  CROP  P22 P22_c01.jpg scan_box=1122,2153,1550,2274 size=700x198
2026-12-02 08:14:44 UTC  CROP  P18 P18_c03.jpg scan_box=1246,1486,1360,1539 size=700x325
2026-12-02 08:16:57 UTC  READINGS  places=18 letters=36 seen_sha256=26b19828b9a02f1152396c48d3c1fc2cbbd0b057a5e3b640a4ee194b75f32b4d
2026-12-02 08:19:02 UTC  CROP  P18 P18_c04.jpg scan_box=272,1594,404,1665 size=700x377
2026-12-02 08:19:02 UTC  CROP  P21 P21_c02.jpg scan_box=565,2097,815,2197 size=700x280
2026-12-02 08:22:04 UTC  APPLY  places=18 changed=9 page_sha256=4b759d138f98ebfaabc1097a65757ec92122ca378b21c3643909a34bb844fb86 answers_sha256=d401c39a34a83bb79554a974911786ab11a77390e41ebc47fa953544ed252c2d unknown_commands=0
2026-12-02 08:22:04 UTC  DONE  all conditions hold
2026-12-02 08:23:55 UTC  DONE  all conditions hold
```
