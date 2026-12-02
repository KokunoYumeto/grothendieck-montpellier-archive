# How the run worked: Q14_08_14_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_08_14_019

Page: cote 14, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 09:54:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:36:31 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=26
2026-12-02 09:38:08 UTC  CROP  P01 P01_c01.jpg scan_box=373,290,443,373 size=590x700
2026-12-02 09:38:08 UTC  CROP  P02 P02_c01.jpg scan_box=416,453,489,528 size=681x700
2026-12-02 09:38:09 UTC  CROP  P03 P03_c01.jpg scan_box=808,474,1141,541 size=700x141
2026-12-02 09:38:09 UTC  CROP  P04 P04_c01.jpg scan_box=211,570,714,652 size=700x114
2026-12-02 09:38:09 UTC  CROP  P05 P05_c01.jpg scan_box=726,562,993,616 size=700x142
2026-12-02 09:38:09 UTC  CROP  P06 P06_c01.jpg scan_box=393,694,470,787 size=580x700
2026-12-02 09:38:09 UTC  CROP  P07 P07_c01.jpg scan_box=773,700,1032,758 size=700x157
2026-12-02 09:38:10 UTC  CROP  P08 P08_c01.jpg scan_box=1344,668,1445,752 size=700x582
2026-12-02 09:38:10 UTC  CROP  P10 P10_c01.jpg scan_box=825,978,1069,1039 size=700x175
2026-12-02 09:38:10 UTC  CROP  P11 P11_c01.jpg scan_box=327,1004,497,1096 size=700x379
2026-12-02 09:38:10 UTC  CROP  P12 P12_c01.jpg scan_box=1147,1011,1379,1100 size=700x269
2026-12-02 09:38:10 UTC  CROP  P14 P14_c01.jpg scan_box=861,1312,942,1385 size=700x631
2026-12-02 09:38:11 UTC  CROP  P17 P17_c01.jpg scan_box=835,1439,1046,1525 size=700x285
2026-12-02 09:38:11 UTC  CROP  P19 P19_c01.jpg scan_box=757,1576,1162,1651 size=700x130
2026-12-02 09:38:11 UTC  CROP  P20 P20_c01.jpg scan_box=452,1801,580,1856 size=700x301
2026-12-02 09:38:11 UTC  CROP  P22 P22_c01.jpg scan_box=1354,1790,1505,1848 size=700x269
2026-12-02 09:38:11 UTC  CROP  P24 P24_c01.jpg scan_box=735,1938,1031,2010 size=700x170
2026-12-02 09:38:12 UTC  CROP  P24 P24_c02.jpg scan_box=1085,1939,1165,1998 size=700x516
2026-12-02 09:38:12 UTC  CROP  P24 P24_c03.jpg scan_box=817,2024,981,2093 size=700x295
2026-12-02 09:38:12 UTC  CROP  P25 P25_c01.jpg scan_box=1284,2029,1430,2114 size=700x408
2026-12-02 09:38:12 UTC  CROP  P26 P26_c01.jpg scan_box=1459,2055,1603,2116 size=700x297
2026-12-02 09:38:12 UTC  CROP  P27 P27_c01.jpg scan_box=116,1869,434,1958 size=700x196 on=G05
2026-12-02 09:40:06 UTC  READINGS  places=20 letters=40 seen_sha256=13f314416b73d309bf112f04dc73f9926e63f0b61a43221d287c313fd18d36b6
2026-12-02 09:41:42 UTC  CROP  P04 P04_c02.jpg scan_box=624,566,711,618 size=700x418
2026-12-02 09:42:38 UTC  CROP  P25 P25_c02.jpg scan_box=1089,2022,1638,2073 size=700x65
2026-12-02 09:43:51 UTC  APPLY  places=20 changed=11 page_sha256=afab849248ccc126ef8b1824d5dedebfcccb9e0ff2f951a43e50a3f88afde703 answers_sha256=ca567a06247729d08fa64b193c2b9e3b812fcd3e973db061f5bd4f8c9ba4ba08 unknown_commands=0
2026-12-02 09:43:51 UTC  DONE  all conditions hold
2026-12-02 09:54:58 UTC  DONE  all conditions hold
```
