# How the run worked: Q19_07_19_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_07_19_040

Page: cote 19, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 12:45:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 10 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:22:37 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=29
2026-12-02 12:24:06 UTC  CROP  P01 P01_c01.jpg scan_box=216,86,496,146 size=700x150
2026-12-02 12:24:07 UTC  CROP  P02 P02_c01.jpg scan_box=747,72,884,142 size=700x358
2026-12-02 12:24:07 UTC  CROP  P02 P02_c02.jpg scan_box=995,219,1209,296 size=700x252
2026-12-02 12:24:07 UTC  CROP  P02 P02_c03.jpg scan_box=1327,221,1636,298 size=700x174
2026-12-02 12:24:07 UTC  CROP  P03 P03_c01.jpg scan_box=1050,449,1502,533 size=700x130
2026-12-02 12:24:08 UTC  CROP  P04 P04_c01.jpg scan_box=547,565,673,631 size=700x367
2026-12-02 12:24:08 UTC  CROP  P06 P06_c01.jpg scan_box=1172,714,1475,807 size=700x215
2026-12-02 12:24:08 UTC  CROP  P06 P06_c02.jpg scan_box=1425,645,1664,726 size=700x237
2026-12-02 12:24:08 UTC  CROP  P07 P07_c01.jpg scan_box=1483,716,1595,780 size=700x400
2026-12-02 12:24:08 UTC  CROP  P08 P08_c01.jpg scan_box=336,866,422,925 size=700x480
2026-12-02 12:24:09 UTC  CROP  P10 P10_c01.jpg scan_box=249,1042,442,1135 size=700x337
2026-12-02 12:24:09 UTC  CROP  P12 P12_c01.jpg scan_box=296,1114,556,1198 size=700x226
2026-12-02 12:24:09 UTC  CROP  P14 P14_c01.jpg scan_box=41,1128,234,1334 size=656x700
2026-12-02 12:24:09 UTC  CROP  P15 P15_c01.jpg scan_box=512,1444,856,1578 size=700x273
2026-12-02 12:24:10 UTC  CROP  P16 P16_c01.jpg scan_box=849,1415,1080,1501 size=700x261
2026-12-02 12:24:10 UTC  CROP  P17 P17_c01.jpg scan_box=1073,1378,1337,1473 size=700x252
2026-12-02 12:24:10 UTC  CROP  P18 P18_c01.jpg scan_box=823,1499,952,1581 size=700x445
2026-12-02 12:24:10 UTC  CROP  P19 P19_c01.jpg scan_box=737,1568,1198,1654 size=700x131
2026-12-02 12:24:10 UTC  CROP  P20 P20_c01.jpg scan_box=955,1663,1288,1737 size=700x156
2026-12-02 12:24:11 UTC  CROP  P21 P21_c01.jpg scan_box=788,1813,1068,1908 size=700x238
2026-12-02 12:24:11 UTC  CROP  P23 P23_c01.jpg scan_box=298,1907,389,1996 size=700x685
2026-12-02 12:24:11 UTC  CROP  P24 P24_c01.jpg scan_box=476,1912,628,1992 size=700x368
2026-12-02 12:24:11 UTC  CROP  P25 P25_c01.jpg scan_box=904,1885,1255,1960 size=700x150
2026-12-02 12:24:11 UTC  CROP  P27 P27_c01.jpg scan_box=738,1939,1205,2035 size=700x144
2026-12-02 12:24:12 UTC  CROP  P28 P28_c01.jpg scan_box=1334,1918,1548,2004 size=700x281
2026-12-02 12:24:12 UTC  CROP  X01 X01_c01.jpg scan_box=319,670,395,750 size=665x700 on=G02
2026-12-02 12:26:53 UTC  READINGS  places=23 letters=46 seen_sha256=deda9b163e12837d271c62bf2836f6733ccc0ddcb871993959d2aaaea52898ae
2026-12-02 12:29:44 UTC  CROP  X01 X01_c02.jpg scan_box=506,464,812,552 size=700x201 on=G02
2026-12-02 12:32:07 UTC  APPLY  places=23 changed=9 page_sha256=5bd86b023f9087d3cf0959941d15737170fffc2473553a4c255a4e19673f7509 answers_sha256=e8e62b27df38e3d98f1b2ecff8da486ab5e809f438997e9f97730e0c4994d0cc unknown_commands=0
2026-12-02 12:32:07 UTC  DONE  all conditions hold
2026-12-02 12:43:22 UTC  APPLY  places=23 changed=9 page_sha256=5bd86b023f9087d3cf0959941d15737170fffc2473553a4c255a4e19673f7509 answers_sha256=8cf1821368af41ad386dd157ad93fc30c51e738bcd32b748e130975297d44618 unknown_commands=0
2026-12-02 12:43:22 UTC  DONE  all conditions hold
2026-12-02 12:45:38 UTC  DONE  all conditions hold
```
