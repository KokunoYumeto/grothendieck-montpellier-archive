# How the run worked: Q62_12_62_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_12_62_019

Page: cote 62, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 8 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 8 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:27:33 UTC  PLACES  places=25 pictures=4 his=0 placed_by_map=22
2026-12-02 12:30:37 UTC  CROP  P01 P01_c01.jpg scan_box=806,61,973,122 size=700x256
2026-12-02 12:30:37 UTC  CROP  P02 P02_c01.jpg scan_box=155,319,460,408 size=700x204
2026-12-02 12:30:38 UTC  CROP  P03 P03_c01.jpg scan_box=1415,154,1681,260 size=700x279
2026-12-02 12:30:38 UTC  CROP  P03 P03_c02.jpg scan_box=1409,263,1683,371 size=700x276
2026-12-02 12:30:38 UTC  CROP  P05 P05_c01.jpg scan_box=1273,437,1335,501 size=678x700
2026-12-02 12:30:38 UTC  CROP  P06 P06_c01.jpg scan_box=1330,434,1676,529 size=700x192
2026-12-02 12:30:38 UTC  CROP  P07 P07_c01.jpg scan_box=1406,511,1670,558 size=700x125
2026-12-02 12:30:39 UTC  CROP  P08 P08_c01.jpg scan_box=152,677,437,796 size=700x292 on=G02
2026-12-02 12:30:39 UTC  CROP  P10 P10_c01.jpg scan_box=1274,541,1676,660 size=700x207
2026-12-02 12:30:39 UTC  CROP  P11 P11_c01.jpg scan_box=1307,636,1670,710 size=700x143
2026-12-02 12:30:39 UTC  CROP  P12 P12_c01.jpg scan_box=446,877,873,1018 size=700x231 on=page.jpg
2026-12-02 12:30:39 UTC  CROP  P13 P13_c01.jpg scan_box=869,877,1170,988 size=700x258 on=page.jpg
2026-12-02 12:30:39 UTC  CROP  P14 P14_c01.jpg scan_box=203,1075,377,1206 size=700x527
2026-12-02 12:30:40 UTC  CROP  P15 P15_c01.jpg scan_box=462,1073,840,1188 size=700x213
2026-12-02 12:30:40 UTC  CROP  P15 P15_c02.jpg scan_box=1295,1072,1462,1193 size=700x507
2026-12-02 12:30:40 UTC  CROP  P16 P16_c01.jpg scan_box=726,1420,1137,1520 size=700x170
2026-12-02 12:30:40 UTC  CROP  P16 P16_c02.jpg scan_box=1276,1421,1540,1572 size=700x400
2026-12-02 12:30:41 UTC  CROP  P17 P17_c01.jpg scan_box=162,1664,484,1819 size=700x337
2026-12-02 12:30:41 UTC  CROP  P18 P18_c01.jpg scan_box=650,1764,946,1985 size=700x523
2026-12-02 12:30:41 UTC  CROP  P20 P20_c01.jpg scan_box=497,1986,1063,2087 size=700x125
2026-12-02 12:30:41 UTC  CROP  P21 P21_c01.jpg scan_box=1138,1926,1316,2053 size=700x499
2026-12-02 12:30:41 UTC  CROP  P22 P22_c01.jpg scan_box=1226,1885,1655,2146 size=700x426
2026-12-02 12:30:41 UTC  CROP  P23 P23_c01.jpg scan_box=488,1994,1012,2083 size=700x119
2026-12-02 12:32:55 UTC  READINGS  places=25 letters=50 seen_sha256=168d995432532e7f98a3e5e14a6ac672c450e83857a6c578a51da2fbfd221224
2026-12-02 12:35:44 UTC  CROP  P03 P03_c03.jpg scan_box=735,166,1406,360 size=700x202
2026-12-02 12:35:44 UTC  CROP  P12 P12_c02.jpg scan_box=320,884,438,1007 size=672x700 on=page.jpg
2026-12-02 12:35:44 UTC  CROP  P13 P13_c02.jpg scan_box=1285,1069,1462,1193 size=700x490 on=G03
2026-12-02 12:35:44 UTC  CROP  P14 P14_c02.jpg scan_box=178,1373,231,1443 size=530x700
2026-12-02 12:35:45 UTC  CROP  P15 P15_c03.jpg scan_box=1265,1420,1439,1517 size=700x390
2026-12-02 12:35:45 UTC  CROP  P16 P16_c03.jpg scan_box=935,1572,1140,1722 size=700x512
2026-12-02 12:35:45 UTC  CROP  P20 P20_c02.jpg scan_box=1134,1922,1336,1978 size=700x194
2026-12-02 12:35:45 UTC  CROP  P24 P24_c01.jpg scan_box=16,617,199,795 size=700x681 on=G02
2026-12-02 12:35:45 UTC  CROP  X01 X01_c01.jpg scan_box=1246,474,1670,570 size=700x158 on=G02
2026-12-02 12:39:13 UTC  APPLY  places=25 changed=14 page_sha256=cefe6cea6261345db383728cc5ff4b4d074f48dda6e452e243e6f9f89259ad1f answers_sha256=1990e581baae80dbec1ea4a9ef17f82d7dda4b91d9c972c0e539879ddb064292 unknown_commands=0
2026-12-02 12:39:14 UTC  DONE  all conditions hold
2026-12-02 13:01:52 UTC  DONE  all conditions hold
2026-12-02 13:03:44 UTC  DONE  all conditions hold
```
