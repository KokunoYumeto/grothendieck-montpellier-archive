# How the run worked: Q19_04_19_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_04_19_020

Page: cote 19, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 09:16:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:26:54 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=26
2026-12-02 08:27:42 UTC  CROP  P01 P01_c01.jpg scan_box=603,74,973,160 size=700x163
2026-12-02 08:27:42 UTC  CROP  P01 P01_c02.jpg scan_box=986,78,1341,166 size=700x174
2026-12-02 08:27:42 UTC  CROP  P02 P02_c01.jpg scan_box=812,189,1252,278 size=700x142
2026-12-02 08:27:42 UTC  CROP  P03 P03_c01.jpg scan_box=1086,276,1615,354 size=700x103
2026-12-02 08:27:42 UTC  CROP  P04 P04_c01.jpg scan_box=598,353,810,421 size=700x225
2026-12-02 08:27:43 UTC  CROP  P05 P05_c01.jpg scan_box=1316,349,1451,422 size=700x379
2026-12-02 08:27:43 UTC  CROP  P06 P06_c01.jpg scan_box=531,516,707,603 size=700x346
2026-12-02 08:27:43 UTC  CROP  P07 P07_c01.jpg scan_box=757,521,861,591 size=700x471
2026-12-02 08:27:43 UTC  CROP  P08 P08_c01.jpg scan_box=1172,541,1274,600 size=700x405
2026-12-02 08:27:43 UTC  CROP  P09 P09_c01.jpg scan_box=1474,526,1632,598 size=700x319
2026-12-02 08:27:43 UTC  CROP  P10 P10_c01.jpg scan_box=294,719,576,806 size=700x216
2026-12-02 08:27:43 UTC  CROP  P11 P11_c01.jpg scan_box=668,822,890,915 size=700x293
2026-12-02 08:27:44 UTC  CROP  P12 P12_c01.jpg scan_box=1290,917,1696,997 size=700x138
2026-12-02 08:27:44 UTC  CROP  P13 P13_c01.jpg scan_box=876,1017,1179,1102 size=700x196
2026-12-02 08:27:44 UTC  CROP  P14 P14_c01.jpg scan_box=1500,1242,1633,1325 size=700x437
2026-12-02 08:27:44 UTC  CROP  P15 P15_c01.jpg scan_box=416,1455,505,1504 size=700x385
2026-12-02 08:27:44 UTC  CROP  P16 P16_c01.jpg scan_box=1059,1435,1405,1522 size=700x176
2026-12-02 08:27:44 UTC  CROP  P17 P17_c01.jpg scan_box=1289,1631,1669,1753 size=700x225
2026-12-02 08:27:44 UTC  CROP  P18 P18_c01.jpg scan_box=1026,1755,1340,1851 size=700x214
2026-12-02 08:27:45 UTC  CROP  P19 P19_c01.jpg scan_box=839,1874,1600,1988 size=700x105
2026-12-02 08:27:45 UTC  CROP  P20 P20_c01.jpg scan_box=1142,1974,1583,2046 size=700x114
2026-12-02 08:27:45 UTC  CROP  P21 P21_c01.jpg scan_box=533,2059,745,2127 size=700x225
2026-12-02 08:27:45 UTC  CROP  P22 P22_c01.jpg scan_box=1192,2042,1624,2148 size=700x172
2026-12-02 08:27:45 UTC  CROP  P23 P23_c01.jpg scan_box=438,2145,766,2209 size=700x137
2026-12-02 08:27:45 UTC  CROP  P24 P24_c01.jpg scan_box=950,2149,1157,2206 size=700x193
2026-12-02 08:27:45 UTC  CROP  P25 P25_c01.jpg scan_box=1243,2144,1385,2198 size=700x266
2026-12-02 08:27:46 UTC  CROP  P26 P26_c01.jpg scan_box=1393,2144,1577,2210 size=700x251
2026-12-02 08:28:31 UTC  READINGS  places=26 letters=52 seen_sha256=5c5826c61ea5121dd4129e0f55226ce2fa05462dc1b7d2e0ea296b4f40476575
2026-12-02 08:29:38 UTC  CROP  X01 X01_c01.jpg scan_box=1038,196,1253,280 size=700x273 on=G01
2026-12-02 08:29:38 UTC  CROP  P10 P10_c02.jpg scan_box=672,716,1110,801 size=700x136
2026-12-02 08:31:03 UTC  APPLY  places=26 changed=14 page_sha256=f07a84ade2d7385df587c439597227eea8fa18cca0817317596f5dc67c5beae3 answers_sha256=43e67d012b7fc855f1c21a4b955e46e31d04641592aab62adb0fc7e7d11eae70 unknown_commands=0
2026-12-02 08:31:03 UTC  DONE  all conditions hold
2026-12-02 09:16:49 UTC  DONE  all conditions hold
```
