# How the run worked: FIXS12_34_093

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS12_34_093

Page: cote 34, scan 93. Written by tools/done.py from out/progress.log, 2026-12-01 15:22:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 8 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:38:57 UTC  PLACES  places=28 pictures=4 his=0 placed_by_map=28
2026-12-01 10:39:37 UTC  CROP  P02 P02_c01.jpg scan_box=991,185,1049,233 size=700x579
2026-12-01 10:39:37 UTC  CROP  P03 P03_c01.jpg scan_box=887,213,1188,295 size=700x191
2026-12-01 10:39:37 UTC  CROP  P04 P04_c01.jpg scan_box=1092,276,1541,348 size=700x112
2026-12-01 10:39:38 UTC  CROP  P05 P05_c01.jpg scan_box=513,357,702,424 size=700x248
2026-12-01 10:39:38 UTC  CROP  P08 P08_c01.jpg scan_box=768,429,938,483 size=700x222
2026-12-01 10:39:39 UTC  CROP  P11 P11_c01.jpg scan_box=1110,532,1306,633 size=700x361
2026-12-01 10:39:42 UTC  CROP  P12 P12_c01.jpg scan_box=1127,623,1194,665 size=700x439
2026-12-01 10:39:44 UTC  CROP  P14 P14_c01.jpg scan_box=790,874,887,945 size=700x512
2026-12-01 10:39:45 UTC  CROP  P15 P15_c01.jpg scan_box=1161,850,1220,917 size=616x700
2026-12-01 10:39:46 UTC  CROP  P16 P16_c01.jpg scan_box=1233,847,1415,926 size=700x304
2026-12-01 10:39:48 UTC  CROP  P18 P18_c01.jpg scan_box=770,971,862,1034 size=700x479
2026-12-01 10:39:50 UTC  CROP  P19 P19_c01.jpg scan_box=949,963,1014,1033 size=650x700
2026-12-01 10:39:51 UTC  CROP  P20 P20_c01.jpg scan_box=1096,962,1162,1044 size=563x700
2026-12-01 10:39:53 UTC  CROP  P21 P21_c01.jpg scan_box=189,495,668,628 size=700x194 on=G02
2026-12-01 10:39:54 UTC  CROP  P21 P21_c02.jpg scan_box=201,624,587,815 size=700x346 on=G02
2026-12-01 10:39:56 UTC  CROP  P22 P22_c01.jpg scan_box=1234,984,1644,1063 size=700x135
2026-12-01 10:39:57 UTC  CROP  P22 P22_c02.jpg scan_box=319,1101,432,1146 size=700x279
2026-12-01 10:39:58 UTC  CROP  P23 P23_c01.jpg scan_box=327,1153,519,1317 size=700x598
2026-12-01 10:40:00 UTC  CROP  P24 P24_c01.jpg scan_box=1045,1334,1106,1396 size=689x700
2026-12-01 10:40:01 UTC  CROP  P25 P25_c01.jpg scan_box=696,1523,908,1590 size=700x221
2026-12-01 10:40:02 UTC  CROP  P26 P26_c01.jpg scan_box=727,1613,1053,1724 size=700x238
2026-12-01 10:40:03 UTC  CROP  P27 P27_c01.jpg scan_box=498,1820,739,1909 size=700x259
2026-12-01 10:40:05 UTC  CROP  P27 P27_c02.jpg scan_box=937,1816,1057,1890 size=700x432
2026-12-01 10:40:06 UTC  CROP  P27 P27_c03.jpg scan_box=1074,1803,1512,1886 size=700x133
2026-12-01 10:40:08 UTC  CROP  P28 P28_c01.jpg scan_box=329,1924,1034,2035 size=700x110
2026-12-01 10:40:09 UTC  CROP  P28 P28_c02.jpg scan_box=1007,1907,1621,1988 size=700x92
2026-12-01 10:40:55 UTC  READINGS  places=28 letters=46 seen_sha256=1b4d048181d761d2f96ce1e0e64cc9995a36d6e89076e018faf7eaeaa96d4148
2026-12-01 10:41:42 UTC  CROP  P12 P12_c02.jpg scan_box=1120,615,1193,687 size=700x690
2026-12-01 10:41:43 UTC  CROP  P12 P12_c03.jpg scan_box=772,1054,846,1104 size=700x473 on=G03
2026-12-01 10:41:43 UTC  CROP  P24 P24_c02.jpg scan_box=1045,1329,1125,1402 size=700x639
2026-12-01 10:41:44 UTC  CROP  P26 P26_c02.jpg scan_box=324,1651,418,1738 size=700x648
2026-12-01 10:41:45 UTC  CROP  P27 P27_c04.jpg scan_box=297,1816,436,1920 size=700x524
2026-12-01 10:41:45 UTC  CROP  P27 P27_c05.jpg scan_box=1379,1816,1513,1899 size=700x434
2026-12-01 10:41:46 UTC  CROP  P28 P28_c03.jpg scan_box=1488,1913,1620,1972 size=700x313
2026-12-01 10:42:51 UTC  APPLY  places=28 changed=9 page_sha256=f82b6136703c08d7f718c4c3366fd9052be248cbe5c604e46ce378162355676d answers_sha256=248bca0fc5dc75c17f5d8f734496a524ab474119317669f087e801a1bae40658 unknown_commands=0
2026-12-01 10:42:51 UTC  DONE  all conditions hold
2026-12-01 15:22:00 UTC  DONE  all conditions hold
```
