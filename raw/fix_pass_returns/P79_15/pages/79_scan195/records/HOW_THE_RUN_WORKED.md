# How the run worked: P79_15_79_195

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_15_79_195

Page: cote 79, scan 195. Written by tools/done.py from out/progress.log, 2026-12-02 08:08:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 5 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:43:32 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=22
2026-12-02 08:04:31 UTC  CROP  P01 P01_c01.jpg scan_box=292,61,495,131 size=700x241
2026-12-02 08:04:31 UTC  CROP  P02 P02_c01.jpg scan_box=1081,23,1200,99 size=700x447
2026-12-02 08:04:31 UTC  CROP  P05 P05_c01.jpg scan_box=1368,188,1578,282 size=700x313
2026-12-02 08:04:31 UTC  CROP  P06 P06_c01.jpg scan_box=436,324,578,426 size=700x503
2026-12-02 08:04:31 UTC  CROP  P07 P07_c01.jpg scan_box=1196,349,1338,448 size=700x488
2026-12-02 08:04:31 UTC  CROP  P08 P08_c01.jpg scan_box=1365,388,1437,443 size=700x535
2026-12-02 08:04:31 UTC  CROP  P09 P09_c01.jpg scan_box=481,645,820,739 size=700x194
2026-12-02 08:04:32 UTC  CROP  P09 P09_c02.jpg scan_box=879,641,999,722 size=700x472
2026-12-02 08:04:32 UTC  CROP  P14 P14_c01.jpg scan_box=762,1063,1052,1163 size=700x241
2026-12-02 08:04:32 UTC  CROP  P16 P16_c01.jpg scan_box=445,1186,804,1317 size=700x255
2026-12-02 08:04:32 UTC  CROP  P17 P17_c01.jpg scan_box=935,1483,1510,1594 size=700x135
2026-12-02 08:04:32 UTC  CROP  P18 P18_c01.jpg scan_box=582,1638,1176,1773 size=700x159
2026-12-02 08:04:32 UTC  CROP  P18 P18_c02.jpg scan_box=1219,1582,1621,1723 size=700x246
2026-12-02 08:04:32 UTC  CROP  P19 P19_c01.jpg scan_box=298,1802,714,1924 size=700x205
2026-12-02 08:04:33 UTC  CROP  P20 P20_c01.jpg scan_box=505,2015,850,2121 size=700x215
2026-12-02 08:04:33 UTC  CROP  P21 P21_c01.jpg scan_box=647,2088,731,2147 size=700x492
2026-12-02 08:04:33 UTC  CROP  P22 P22_c01.jpg scan_box=608,2156,859,2265 size=700x304
2026-12-02 08:04:33 UTC  CROP  P22 P22_c02.jpg scan_box=858,2153,1167,2253 size=700x227
2026-12-02 08:04:33 UTC  CROP  P22 P22_c03.jpg scan_box=1191,2113,1465,2199 size=700x220
2026-12-02 08:05:55 UTC  READINGS  places=15 letters=29 seen_sha256=cf9782829f16163ff990c3f9e401cd8e1e1104eb7ac22ad6425ebe602d52029b
2026-12-02 08:06:34 UTC  CROP  P09 P09_c03.jpg scan_box=921,718,1076,812 size=700x425
2026-12-02 08:06:34 UTC  CROP  P20 P20_c02.jpg scan_box=307,2067,433,2152 size=700x472
2026-12-02 08:08:02 UTC  APPLY  places=15 changed=10 page_sha256=bf6faebc83e42790d56560bf69e95507d8a2b1379d9fc419c089e3aeb00503a5 answers_sha256=717810e589bd5c9df4315e8176210929a8fea8def0db3fa423fd5995bd21be5d unknown_commands=0
2026-12-02 08:08:02 UTC  DONE  all conditions hold
```
