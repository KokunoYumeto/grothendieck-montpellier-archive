# How the run worked: Q86_03_86_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_03_86_016

Page: cote 86, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:51:47 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=20
2026-12-02 11:53:16 UTC  CROP  P01 P01_c01.jpg scan_box=243,171,886,260 size=700x97
2026-12-02 11:53:16 UTC  CROP  P02 P02_c01.jpg scan_box=420,278,727,374 size=700x219
2026-12-02 11:53:16 UTC  CROP  P03 P03_c01.jpg scan_box=417,344,849,482 size=700x224
2026-12-02 11:53:16 UTC  CROP  P03 P03_c02.jpg scan_box=1296,372,1666,476 size=700x197
2026-12-02 11:53:16 UTC  CROP  P04 P04_c01.jpg scan_box=283,933,1090,1109 size=700x153
2026-12-02 11:53:17 UTC  CROP  P05 P05_c01.jpg scan_box=22,1037,225,1238 size=700x693
2026-12-02 11:53:17 UTC  CROP  P06 P06_c01.jpg scan_box=74,1101,185,1205 size=700x656
2026-12-02 11:53:17 UTC  CROP  P07 P07_c01.jpg scan_box=25,1149,119,1238 size=700x663
2026-12-02 11:53:17 UTC  CROP  P08 P08_c01.jpg scan_box=860,1134,955,1230 size=693x700
2026-12-02 11:53:17 UTC  CROP  P10 P10_c01.jpg scan_box=951,1281,1431,1437 size=700x228
2026-12-02 11:53:17 UTC  CROP  P11 P11_c01.jpg scan_box=562,1518,1012,1630 size=700x174
2026-12-02 11:53:18 UTC  CROP  P12 P12_c01.jpg scan_box=1053,1498,1397,1639 size=700x287
2026-12-02 11:53:18 UTC  CROP  P13 P13_c01.jpg scan_box=1107,1637,1226,1725 size=700x518
2026-12-02 11:53:18 UTC  CROP  P14 P14_c01.jpg scan_box=262,1698,529,1782 size=700x220
2026-12-02 11:53:18 UTC  CROP  P15 P15_c01.jpg scan_box=908,1715,1057,1807 size=700x432
2026-12-02 11:53:18 UTC  CROP  P16 P16_c01.jpg scan_box=518,1813,752,1892 size=700x236
2026-12-02 11:53:18 UTC  CROP  P18 P18_c01.jpg scan_box=1089,2059,1350,2147 size=700x236
2026-12-02 11:53:19 UTC  CROP  P20 P20_c01.jpg scan_box=806,2111,959,2203 size=700x421
2026-12-02 11:53:19 UTC  CROP  P23 P23_c01.jpg scan_box=808,2245,1067,2337 size=700x249
2026-12-02 11:53:19 UTC  CROP  P24 P24_c01.jpg scan_box=27,807,400,885 size=700x146 on=G03
2026-12-02 11:53:19 UTC  CROP  P24 P24_c02.jpg scan_box=395,804,815,884 size=700x133 on=G03
2026-12-02 11:54:48 UTC  CROP  P04 P04_c02.jpg scan_box=519,989,664,1106 size=700x565
2026-12-02 11:54:48 UTC  CROP  P04 P04_c03.jpg scan_box=1327,774,1505,876 size=700x401
2026-12-02 11:55:39 UTC  READINGS  places=19 letters=37 seen_sha256=681efffd56ecc777f343f3c43628013af58948863d35d5f132c529a2f72fc68d
2026-12-02 11:58:13 UTC  CROP  P03 P03_c03.jpg scan_box=809,654,1002,741 size=700x316
2026-12-02 12:01:01 UTC  APPLY  places=19 changed=8 page_sha256=e7d6ac462410c00ac6f47f1af607faee9d4ceb37c1bf4e250ee7040f71683b0c answers_sha256=572731322a0dcd57a1592cd5487ce1befcbbdbc41e33dc0fb5b1bd172ed22df0 unknown_commands=0
2026-12-02 12:01:01 UTC  DONE  all conditions hold
2026-12-02 12:19:12 UTC  DONE  all conditions hold
```
