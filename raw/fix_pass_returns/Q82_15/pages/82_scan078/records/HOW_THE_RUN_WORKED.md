# How the run worked: Q82_15_82_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_15_82_078

Page: cote 82, scan 78. Written by tools/done.py from out/progress.log, 2026-12-02 12:26:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 6 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:50:47 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=23
2026-12-02 11:52:56 UTC  CROP  P02 P02_c01.jpg scan_box=1505,34,1599,184 size=439x700
2026-12-02 11:52:56 UTC  CROP  P03 P03_c01.jpg scan_box=1179,227,1343,361 size=700x572
2026-12-02 11:52:56 UTC  CROP  P04 P04_c01.jpg scan_box=695,355,786,464 size=584x700
2026-12-02 11:52:57 UTC  CROP  P07 P07_c01.jpg scan_box=1314,525,1668,694 size=700x334
2026-12-02 11:52:57 UTC  CROP  P08 P08_c01.jpg scan_box=760,674,1207,799 size=700x196
2026-12-02 11:52:57 UTC  CROP  P09 P09_c01.jpg scan_box=1296,928,1455,1015 size=700x383
2026-12-02 11:52:57 UTC  CROP  P10 P10_c01.jpg scan_box=389,1062,620,1232 size=700x515
2026-12-02 11:52:57 UTC  CROP  P11 P11_c01.jpg scan_box=632,1216,882,1351 size=700x378
2026-12-02 11:52:57 UTC  CROP  P12 P12_c01.jpg scan_box=408,1346,745,1433 size=700x181
2026-12-02 11:52:58 UTC  CROP  P13 P13_c01.jpg scan_box=712,1411,1024,1545 size=700x301
2026-12-02 11:52:58 UTC  CROP  P15 P15_c01.jpg scan_box=674,1613,906,1699 size=700x259
2026-12-02 11:52:58 UTC  CROP  P16 P16_c01.jpg scan_box=978,1709,1144,1778 size=700x291
2026-12-02 11:52:58 UTC  CROP  P17 P17_c01.jpg scan_box=1395,1691,1476,1774 size=683x700
2026-12-02 11:52:58 UTC  CROP  P18 P18_c01.jpg scan_box=1184,1744,1545,1868 size=700x240
2026-12-02 11:52:58 UTC  CROP  P19 P19_c01.jpg scan_box=315,1924,404,2066 size=439x700
2026-12-02 11:52:58 UTC  CROP  P21 P21_c01.jpg scan_box=310,2126,746,2212 size=700x138
2026-12-02 11:52:59 UTC  CROP  P22 P22_c01.jpg scan_box=1402,2079,1548,2160 size=700x388
2026-12-02 11:52:59 UTC  CROP  P23 P23_c01.jpg scan_box=1069,2163,1213,2259 size=700x467
2026-12-02 11:52:59 UTC  CROP  P24 P24_c01.jpg scan_box=1425,2178,1532,2260 size=700x536
2026-12-02 11:52:59 UTC  CROP  P25 P25_c01.jpg scan_box=20,84,289,383 size=630x700
2026-12-02 11:52:59 UTC  CROP  P25 P25_c02.jpg scan_box=20,295,287,616 size=582x700
2026-12-02 11:52:59 UTC  CROP  P26 P26_c01.jpg scan_box=43,630,320,786 size=700x394
2026-12-02 11:53:00 UTC  CROP  P26 P26_c02.jpg scan_box=23,743,316,988 size=700x585
2026-12-02 11:55:08 UTC  READINGS  places=21 letters=42 seen_sha256=46a19e7eaadebc42544fcd1ef1bfa978e63e08dd50bfd9bfbf7a81e5796b9904
2026-12-02 11:57:26 UTC  CROP  P26 P26_c03.jpg scan_box=212,723,320,818 size=700x616
2026-12-02 11:57:26 UTC  CROP  X01 X01_c01.jpg scan_box=1369,14,1461,92 size=700x593 on=G01
2026-12-02 11:57:26 UTC  CROP  X02 X02_c01.jpg scan_box=650,508,908,623 size=700x312 on=G02
2026-12-02 11:57:27 UTC  CROP  P14 P14_c01.jpg scan_box=987,1506,1085,1632 size=544x700 on=G04
2026-12-02 12:00:30 UTC  APPLY  places=21 changed=17 page_sha256=6c48a79450c9e44c7d3745919c493576964f1ce6a776ba5cb2544ca8fe7a3bb6 answers_sha256=8ccd1edd407e18c3bf355acf49483a5cf1a63eda4492258547eba43dea768be5 unknown_commands=0
2026-12-02 12:00:30 UTC  DONE  all conditions hold
2026-12-02 12:06:29 UTC  APPLY  places=21 changed=17 page_sha256=6c48a79450c9e44c7d3745919c493576964f1ce6a776ba5cb2544ca8fe7a3bb6 answers_sha256=0b3a0013c60ac7af9a565a08ee9a31c7b44752d84b1c58f5db87598fb817ea90 unknown_commands=0
2026-12-02 12:06:29 UTC  DONE  all conditions hold
2026-12-02 12:09:14 UTC  DONE  all conditions hold
2026-12-02 12:26:00 UTC  DONE  all conditions hold
```
