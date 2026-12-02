# How the run worked: Q58_02_58_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_02_58_038

Page: cote 58, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:15:15 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=27
2026-12-02 12:17:20 UTC  CROP  P01 P01_c01.jpg scan_box=110,19,198,92 size=700x581
2026-12-02 12:17:20 UTC  CROP  P02 P02_c01.jpg scan_box=203,18,674,101 size=700x123
2026-12-02 12:17:21 UTC  CROP  P03 P03_c01.jpg scan_box=1001,27,1085,97 size=700x583
2026-12-02 12:17:21 UTC  CROP  P04 P04_c01.jpg scan_box=1086,23,1168,103 size=700x683
2026-12-02 12:17:21 UTC  CROP  P05 P05_c01.jpg scan_box=1165,24,1302,108 size=700x429
2026-12-02 12:17:21 UTC  CROP  P06 P06_c01.jpg scan_box=986,103,1278,188 size=700x204
2026-12-02 12:17:21 UTC  CROP  P06 P06_c02.jpg scan_box=1274,109,1580,196 size=700x199
2026-12-02 12:17:21 UTC  CROP  P11 P11_c01.jpg scan_box=272,823,414,919 size=700x473
2026-12-02 12:17:22 UTC  CROP  P12 P12_c01.jpg scan_box=1094,722,1670,857 size=700x164
2026-12-02 12:17:22 UTC  CROP  P13 P13_c01.jpg scan_box=1376,845,1661,924 size=700x194
2026-12-02 12:17:22 UTC  CROP  P14 P14_c01.jpg scan_box=639,946,900,1040 size=700x252
2026-12-02 12:17:22 UTC  CROP  P14 P14_c02.jpg scan_box=908,947,1298,1099 size=700x273
2026-12-02 12:17:22 UTC  CROP  P15 P15_c01.jpg scan_box=856,1102,1332,1180 size=700x115
2026-12-02 12:17:22 UTC  CROP  P16 P16_c01.jpg scan_box=310,1349,606,1455 size=700x251
2026-12-02 12:17:23 UTC  CROP  P17 P17_c01.jpg scan_box=1153,1319,1607,1418 size=700x153
2026-12-02 12:17:23 UTC  CROP  P18 P18_c01.jpg scan_box=290,1517,1143,1643 size=700x103
2026-12-02 12:17:23 UTC  CROP  P21 P21_c01.jpg scan_box=419,1733,864,1819 size=700x135
2026-12-02 12:17:23 UTC  CROP  P22 P22_c01.jpg scan_box=863,1728,1343,1809 size=700x118
2026-12-02 12:17:23 UTC  CROP  P23 P23_c01.jpg scan_box=449,1820,525,1910 size=591x700
2026-12-02 12:17:24 UTC  CROP  P24 P24_c01.jpg scan_box=762,1774,1495,2067 size=700x280
2026-12-02 12:17:24 UTC  CROP  P28 P28_c01.jpg scan_box=30,809,225,1344 size=255x700 on=page.jpg
2026-12-02 12:17:24 UTC  CROP  P28 P28_c02.jpg scan_box=26,1298,252,1791 size=321x700 on=page.jpg
2026-12-02 12:17:24 UTC  CROP  P29 P29_c01.jpg scan_box=49,1848,607,2135 size=700x360 on=page.jpg
2026-12-02 12:19:59 UTC  READINGS  places=21 letters=42 seen_sha256=c027ee2807aca16c548059b345de15c648014277718988ec3d56c3f140788fe6
2026-12-02 12:21:37 UTC  CROP  P12 P12_c02.jpg scan_box=1105,792,1306,850 size=700x202
2026-12-02 12:21:37 UTC  CROP  P12 P12_c03.jpg scan_box=1510,727,1677,806 size=700x331
2026-12-02 12:24:50 UTC  APPLY  places=21 changed=5 page_sha256=744a437da1103f2ed057a4a14abb51c2d27ca5a85aa5e184c04c058b9b4b410d answers_sha256=833df2e3dfd237e859f1c2fd615e060cd40d37754ca32125ef9304222f97e2ab unknown_commands=0
2026-12-02 12:24:51 UTC  DONE  all conditions hold
2026-12-02 12:52:16 UTC  DONE  all conditions hold
```
