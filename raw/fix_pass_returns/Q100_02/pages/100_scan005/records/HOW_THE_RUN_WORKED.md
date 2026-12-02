# How the run worked: Q100_02_100_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_02_100_005

Page: cote 100, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:24:47 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=13
2026-12-02 12:26:24 UTC  CROP  P01 P01_c01.jpg scan_box=147,230,350,321 size=700x314
2026-12-02 12:26:24 UTC  CROP  P02 P02_c01.jpg scan_box=497,412,638,516 size=700x516
2026-12-02 12:26:25 UTC  CROP  P03 P03_c01.jpg scan_box=416,508,673,592 size=700x229
2026-12-02 12:26:25 UTC  CROP  P05 P05_c01.jpg scan_box=439,672,772,758 size=700x181 on=G02
2026-12-02 12:26:25 UTC  CROP  P05 P05_c02.jpg scan_box=781,604,918,678 size=700x378 on=G02
2026-12-02 12:26:25 UTC  CROP  P07 P07_c01.jpg scan_box=716,892,994,979 size=700x219 on=G03
2026-12-02 12:26:26 UTC  CROP  P08 P08_c01.jpg scan_box=1217,939,1598,1029 size=700x165 on=G03
2026-12-02 12:26:26 UTC  CROP  P11 P11_c01.jpg scan_box=1354,1222,1710,1338 size=700x228 on=G04
2026-12-02 12:26:26 UTC  CROP  P12 P12_c01.jpg scan_box=882,1325,1354,1452 size=700x188
2026-12-02 12:26:26 UTC  CROP  P12 P12_c02.jpg scan_box=678,1626,1138,1777 size=700x230
2026-12-02 12:26:27 UTC  CROP  P12 P12_c03.jpg scan_box=1208,1810,1544,1937 size=700x265
2026-12-02 12:26:27 UTC  CROP  P13 P13_c01.jpg scan_box=870,2018,1642,2168 size=700x136
2026-12-02 12:26:27 UTC  CROP  P15 P15_c01.jpg scan_box=1022,286,1683,406 size=700x127 on=G01
2026-12-02 12:26:27 UTC  CROP  P16 P16_c01.jpg scan_box=1213,634,1662,832 size=700x309 on=G02
2026-12-02 12:26:27 UTC  CROP  P17 P17_c01.jpg scan_box=1272,847,1705,926 size=700x128 on=G03
2026-12-02 12:26:28 UTC  CROP  X01 X01_c01.jpg scan_box=465,327,723,413 size=700x233 on=G01
2026-12-02 12:27:55 UTC  READINGS  places=12 letters=23 seen_sha256=444bbadf0628a02c9e629449f8ef78f7f2e0ca813f2c80e5472c69b0e259bba6
2026-12-02 12:30:18 UTC  CROP-REFUSED  P15 used=16 cap=16
2026-12-02 12:32:28 UTC  APPLY  places=12 changed=9 page_sha256=f6e3faefd302f1319f1b0a1e3d3747e7f7e765094bc8abda902ae610015090b1 answers_sha256=8135f6fed4471156c0c4624a9c2f0921a63e972a1a13fd15d0335931da3e2eea unknown_commands=0
2026-12-02 12:32:28 UTC  DONE  all conditions hold
2026-12-02 12:49:59 UTC  DONE  all conditions hold
2026-12-02 12:51:00 UTC  DONE  all conditions hold
```
