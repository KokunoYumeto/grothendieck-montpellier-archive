# How the run worked: Q98_04_98_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_04_98_030

Page: cote 98, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:36:27 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=20
2026-12-02 08:37:16 UTC  CROP  P01 P01_c01.jpg scan_box=1149,93,1254,168 size=700x500
2026-12-02 08:37:16 UTC  CROP  P03 P03_c01.jpg scan_box=581,172,995,271 size=700x167
2026-12-02 08:37:16 UTC  CROP  P06 P06_c01.jpg scan_box=337,519,631,591 size=700x171
2026-12-02 08:37:17 UTC  CROP  P07 P07_c01.jpg scan_box=1353,624,1557,688 size=700x220
2026-12-02 08:37:17 UTC  CROP  P09 P09_c01.jpg scan_box=1076,697,1156,766 size=700x604
2026-12-02 08:37:17 UTC  CROP  P10 P10_c01.jpg scan_box=809,964,1616,1068 size=700x90
2026-12-02 08:37:17 UTC  CROP  P11 P11_c01.jpg scan_box=1357,1113,1489,1184 size=700x377
2026-12-02 08:37:18 UTC  CROP  P12 P12_c01.jpg scan_box=1094,1215,1175,1275 size=700x519
2026-12-02 08:37:18 UTC  CROP  P13 P13_c01.jpg scan_box=1415,1206,1614,1302 size=700x338
2026-12-02 08:37:18 UTC  CROP  P14 P14_c01.jpg scan_box=472,1337,693,1438 size=700x320
2026-12-02 08:37:18 UTC  CROP  P15 P15_c01.jpg scan_box=1060,1550,1259,1669 size=700x419
2026-12-02 08:37:18 UTC  CROP  P15 P15_c02.jpg scan_box=399,1467,678,1567 size=700x251
2026-12-02 08:37:19 UTC  CROP  P16 P16_c01.jpg scan_box=1028,1814,1199,1921 size=700x438
2026-12-02 08:37:19 UTC  CROP  P17 P17_c01.jpg scan_box=1219,1800,1419,1912 size=700x392
2026-12-02 08:37:19 UTC  CROP  P18 P18_c01.jpg scan_box=574,1910,857,2026 size=700x287
2026-12-02 08:37:19 UTC  CROP  P20 P20_c01.jpg scan_box=1317,2082,1511,2137 size=700x198
2026-12-02 08:37:20 UTC  CROP  P21 P21_c01.jpg scan_box=62,1848,372,2037 size=700x427 on=G04
2026-12-02 08:38:47 UTC  CROP  P15 P15_c03.jpg scan_box=1219,1683,1377,1781 size=700x434
2026-12-02 08:39:48 UTC  READINGS  places=16 letters=31 seen_sha256=d08462563dcea8564c13d31d424c9aa6f6a9fcc3c6153ae31a2b1bece9c9643a
2026-12-02 08:41:53 UTC  CROP  X01 X01_c01.jpg scan_box=338,513,609,592 size=700x204 on=G01
2026-12-02 08:43:04 UTC  APPLY  places=16 changed=12 page_sha256=c6e5995271610af2f3ceaee606c7c655576ec98e516b1c1d9c1d30fb64bbc401 answers_sha256=dab1bacb1adc0dc3004cef53a0115d74cedb618bc38a5a45feb410465d7212c6 unknown_commands=0
2026-12-02 08:43:04 UTC  DONE  all conditions hold
2026-12-02 09:07:40 UTC  DONE  all conditions hold
```
