# How the run worked: Q154_06_154_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_06_154_075

Page: cote 154, scan 75. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:56:58 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=31
2026-12-02 11:58:28 UTC  CROP  P01 P01_c01.jpg scan_box=728,198,957,292 size=700x287
2026-12-02 11:58:28 UTC  CROP  P02 P02_c01.jpg scan_box=144,356,265,480 size=683x700 on=G02
2026-12-02 11:58:29 UTC  CROP  P03 P03_c01.jpg scan_box=1185,396,1515,522 size=700x267
2026-12-02 11:58:29 UTC  CROP  P05 P05_c01.jpg scan_box=890,689,1194,805 size=700x267
2026-12-02 11:58:30 UTC  CROP  P06 P06_c01.jpg scan_box=171,834,527,966 size=700x260
2026-12-02 11:58:30 UTC  CROP  P08 P08_c01.jpg scan_box=1000,1104,1181,1208 size=700x402
2026-12-02 11:58:31 UTC  CROP  P09 P09_c01.jpg scan_box=171,1210,554,1321 size=700x203
2026-12-02 11:58:31 UTC  CROP  P10 P10_c01.jpg scan_box=711,1212,920,1308 size=700x322
2026-12-02 11:58:32 UTC  CROP  P11 P11_c01.jpg scan_box=1134,1212,1688,1390 size=700x225 on=G03
2026-12-02 11:58:32 UTC  CROP  P12 P12_c01.jpg scan_box=494,1355,669,1489 size=700x536 on=G03
2026-12-02 11:58:33 UTC  CROP  P13 P13_c01.jpg scan_box=151,1472,902,1606 size=700x125 on=G03
2026-12-02 11:58:33 UTC  CROP  P14 P14_c01.jpg scan_box=154,1627,392,1766 size=700x409 on=G03
2026-12-02 11:58:34 UTC  CROP  P15 P15_c01.jpg scan_box=755,1709,1018,1808 size=700x263 on=G04
2026-12-02 12:00:41 UTC  CROP  P08 P08_c02.jpg scan_box=802,1089,1026,1221 size=700x412
2026-12-02 12:00:42 UTC  CROP  P13 P13_c02.jpg scan_box=151,1552,809,1679 size=700x135 on=G03
2026-12-02 12:00:42 UTC  CROP  P16 P16_c01.jpg scan_box=180,1795,796,1982 size=700x213 on=G04
2026-12-02 12:00:43 UTC  CROP  P19 P19_c01.jpg scan_box=2024,721,2699,881 size=700x166 on=G02
2026-12-02 12:00:43 UTC  CROP  P20 P20_c01.jpg scan_box=2265,874,2930,1115 size=700x254 on=G02
2026-12-02 12:00:44 UTC  CROP  P21 P21_c01.jpg scan_box=2445,1018,2943,1188 size=700x239 on=G03
2026-12-02 12:00:44 UTC  CROP  P23 P23_c01.jpg scan_box=2255,1367,2460,1504 size=700x468 on=G03
2026-12-02 12:00:45 UTC  CROP  P24 P24_c01.jpg scan_box=1923,1481,2093,1664 size=650x700 on=G03
2026-12-02 12:00:45 UTC  CROP  P25 P25_c01.jpg scan_box=2362,1481,2528,1654 size=672x700 on=G03
2026-12-02 12:00:46 UTC  CROP  P27 P27_c01.jpg scan_box=2707,1798,2954,1902 size=700x295
2026-12-02 12:00:46 UTC  CROP  P29 P29_c01.jpg scan_box=2013,2074,2166,2181 size=700x490
2026-12-02 12:00:47 UTC  CROP  P30 P30_c01.jpg scan_box=2132,2073,2324,2183 size=700x401
2026-12-02 12:02:03 UTC  READINGS  places=23 letters=46 seen_sha256=f552c1328b6df3adb4c9773beb68561e08085218377771f446193e7252483d05
2026-12-02 12:04:42 UTC  CROP  X01 X01_c01.jpg scan_box=1166,305,1457,416 size=700x267 on=G02
2026-12-02 12:07:26 UTC  APPLY  places=23 changed=17 page_sha256=a025e002eb13b85b66d0dda0b73329304aeb0d16d8a35498d635553017fa1843 answers_sha256=f7dd12d24e5921e9a9b2bf8d2ff461df69c28153f4cd5afb2392aa6af61d027f unknown_commands=0
2026-12-02 12:07:27 UTC  DONE  all conditions hold
2026-12-02 12:11:15 UTC  DONE  all conditions hold
```
