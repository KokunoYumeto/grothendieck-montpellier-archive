# How the run worked: Q27_02_27_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_02_27_009

Page: cote 27, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PLAIN | 2 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:39:59 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=23
2026-12-02 08:41:42 UTC  CROP  P01 P01_c01.jpg scan_box=428,18,515,73 size=700x443
2026-12-02 08:41:42 UTC  CROP  P02 P02_c01.jpg scan_box=1401,188,1518,250 size=700x371
2026-12-02 08:41:42 UTC  CROP  P03 P03_c01.jpg scan_box=1043,262,1208,321 size=700x250
2026-12-02 08:41:42 UTC  CROP  P04 P04_c01.jpg scan_box=1373,309,1656,360 size=700x126
2026-12-02 08:41:43 UTC  CROP  P05 P05_c01.jpg scan_box=1086,349,1208,391 size=700x241
2026-12-02 08:41:43 UTC  CROP  P06 P06_c01.jpg scan_box=222,438,321,494 size=700x396
2026-12-02 08:41:43 UTC  CROP  P07 P07_c01.jpg scan_box=389,445,933,516 size=700x91
2026-12-02 08:41:43 UTC  CROP  P10 P10_c01.jpg scan_box=379,1123,1113,1209 size=700x82
2026-12-02 08:41:43 UTC  CROP  P11 P11_c01.jpg scan_box=373,1403,792,1491 size=700x147
2026-12-02 08:41:43 UTC  CROP  P12 P12_c01.jpg scan_box=222,1475,659,1561 size=700x138
2026-12-02 08:41:44 UTC  CROP  P14 P14_c01.jpg scan_box=806,1550,1084,1622 size=700x181
2026-12-02 08:41:44 UTC  CROP  P15 P15_c01.jpg scan_box=589,1642,881,1724 size=700x197
2026-12-02 08:41:44 UTC  CROP  P16 P16_c01.jpg scan_box=1260,1629,1467,1716 size=700x294
2026-12-02 08:41:44 UTC  CROP  P18 P18_c01.jpg scan_box=290,1969,365,2023 size=700x504
2026-12-02 08:41:44 UTC  CROP  P20 P20_c01.jpg scan_box=693,1944,911,2017 size=700x234
2026-12-02 08:41:44 UTC  CROP  P21 P21_c01.jpg scan_box=298,2046,504,2108 size=700x211
2026-12-02 08:41:45 UTC  CROP  P22 P22_c01.jpg scan_box=640,2019,898,2085 size=700x179
2026-12-02 08:41:45 UTC  CROP  P23 P23_c01.jpg scan_box=978,1990,1285,2062 size=700x164
2026-12-02 08:41:45 UTC  CROP  P24 P24_c01.jpg scan_box=22,2059,95,2144 size=601x700
2026-12-02 08:43:07 UTC  READINGS  places=22 letters=42 seen_sha256=b1bafc6b153d92d4a2ee5b26af338f1f12253049b6eb6071a0a8a6c479d80858
2026-12-02 08:44:12 UTC  CROP  P25 P25_c01.jpg scan_box=1101,676,1624,766 size=700x120 on=G04
2026-12-02 08:44:13 UTC  CROP  P24 P24_c02.jpg scan_box=373,1403,792,1491 size=700x147 on=G05
2026-12-02 08:45:29 UTC  CROP  P03 P03_c02.jpg scan_box=1166,261,1273,319 size=700x379
2026-12-02 08:45:29 UTC  CROP  P01 P01_c02.jpg scan_box=351,22,441,79 size=700x443
2026-12-02 08:47:09 UTC  APPLY  places=22 changed=9 page_sha256=55d1faebf35261aedc8f899d54b46c410363ff0e70c5e5633638ffbd20b46cf5 answers_sha256=1fb1bdbc35f02bfbe347ad01defd25054a098c37e4682fa4a561e4592c155dec unknown_commands=0
2026-12-02 08:47:09 UTC  DONE  all conditions hold
2026-12-02 09:24:33 UTC  DONE  all conditions hold
```
