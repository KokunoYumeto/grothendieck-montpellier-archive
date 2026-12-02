# How the run worked: Q58_06_58_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_06_58_021

Page: cote 58, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 11:22:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:44:22 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=33
2026-12-02 08:46:30 UTC  CROP  P01 P01_c01.jpg scan_box=1384,206,1681,284 size=700x184
2026-12-02 08:46:30 UTC  CROP  P03 P03_c01.jpg scan_box=625,444,790,539 size=700x403
2026-12-02 08:46:30 UTC  CROP  P04 P04_c01.jpg scan_box=676,558,804,640 size=700x448
2026-12-02 08:46:30 UTC  CROP  P05 P05_c01.jpg scan_box=456,691,717,790 size=700x266
2026-12-02 08:46:30 UTC  CROP  P06 P06_c01.jpg scan_box=1050,700,1182,777 size=700x408
2026-12-02 08:46:31 UTC  CROP  P07 P07_c01.jpg scan_box=1392,760,1528,842 size=700x422
2026-12-02 08:46:31 UTC  CROP  P10 P10_c01.jpg scan_box=374,994,838,1085 size=700x137
2026-12-02 08:46:31 UTC  CROP  P17 P17_c01.jpg scan_box=692,1281,904,1371 size=700x297 on=G05
2026-12-02 08:46:31 UTC  CROP  P18 P18_c01.jpg scan_box=954,1275,1131,1367 size=700x364 on=G05
2026-12-02 08:46:31 UTC  CROP  P19 P19_c01.jpg scan_box=1262,1367,1612,1478 size=700x222
2026-12-02 08:46:31 UTC  CROP  P19 P19_c02.jpg scan_box=1319,1276,1596,1356 size=700x202
2026-12-02 08:46:31 UTC  CROP  P20 P20_c01.jpg scan_box=843,1498,944,1576 size=700x541
2026-12-02 08:46:32 UTC  CROP  P23 P23_c01.jpg scan_box=615,1687,966,1761 size=700x148
2026-12-02 08:46:32 UTC  CROP  P24 P24_c01.jpg scan_box=1250,1665,1472,1765 size=700x315
2026-12-02 08:46:32 UTC  CROP  P29 P29_c01.jpg scan_box=438,1904,558,1977 size=700x426
2026-12-02 08:46:32 UTC  CROP  P32 P32_c01.jpg scan_box=1132,1864,1249,1959 size=700x568
2026-12-02 08:46:32 UTC  CROP  P34 P34_c01.jpg scan_box=19,317,406,853 size=505x700
2026-12-02 08:46:32 UTC  CROP  P34 P34_c02.jpg scan_box=19,719,463,1339 size=501x700
2026-12-02 08:47:49 UTC  CROP  P01 P01_c02.jpg scan_box=791,217,1223,283 size=700x107
2026-12-02 08:47:49 UTC  CROP  P33 P33_c01.jpg scan_box=1282,1873,1556,1955 size=700x209
2026-12-02 08:49:17 UTC  CROP  P09 P09_c01.jpg scan_box=1074,890,1470,967 size=700x136
2026-12-02 08:49:17 UTC  CROP  P11 P11_c01.jpg scan_box=1209,954,1616,1037 size=700x143
2026-12-02 08:49:17 UTC  CROP  P15 P15_c01.jpg scan_box=1033,1195,1139,1241 size=700x304
2026-12-02 08:49:18 UTC  CROP  P27 P27_c01.jpg scan_box=1078,1778,1424,1859 size=700x164
2026-12-02 08:49:18 UTC  CROP  P31 P31_c01.jpg scan_box=764,1877,1081,1955 size=700x172
2026-12-02 08:50:19 UTC  READINGS  places=24 letters=47 seen_sha256=36f7cc4e73c68eec1d3565dd40b3ed134baa98a91cf3a23a1752abe18c18ce01
2026-12-02 08:56:03 UTC  APPLY  places=24 changed=15 page_sha256=d200236f65234ebf199807657561a0f77365f5b96b3d946a99f1aadfe5cd293f answers_sha256=84855eece5e662124577b6d24f06a489dfad4f2772d3266455d78b118a0fd899 unknown_commands=0
2026-12-02 08:56:04 UTC  DONE  all conditions hold
2026-12-02 11:22:42 UTC  DONE  all conditions hold
```
