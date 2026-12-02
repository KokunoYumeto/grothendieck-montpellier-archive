# How the run worked: Q93_32_93_123

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_32_93_123

Page: cote 93, scan 123. Written by tools/done.py from out/progress.log, 2026-12-02 09:17:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: P14 (none (G02 x1.00)).

## The log

```
2026-12-02 08:31:46 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=25
2026-12-02 08:32:52 UTC  CROP  P01 P01_c01.jpg scan_box=356,48,473,103 size=700x329
2026-12-02 08:32:52 UTC  CROP  P02 P02_c01.jpg scan_box=816,26,1139,111 size=700x184
2026-12-02 08:32:52 UTC  CROP  P03 P03_c01.jpg scan_box=1300,53,1490,133 size=700x295
2026-12-02 08:32:53 UTC  CROP  P04 P04_c01.jpg scan_box=368,117,563,187 size=700x251
2026-12-02 08:32:53 UTC  CROP  P05 P05_c01.jpg scan_box=775,120,879,185 size=700x438
2026-12-02 08:32:53 UTC  CROP  P05 P05_c02.jpg scan_box=1338,131,1441,193 size=700x421
2026-12-02 08:32:53 UTC  CROP  P09 P09_c01.jpg scan_box=521,438,620,488 size=700x354
2026-12-02 08:32:53 UTC  CROP  P10 P10_c01.jpg scan_box=851,421,1125,527 size=700x271
2026-12-02 08:32:53 UTC  CROP  P10 P10_c02.jpg scan_box=1169,390,1411,522 size=700x382
2026-12-02 08:32:53 UTC  CROP  P11 P11_c01.jpg scan_box=325,533,500,587 size=700x216
2026-12-02 08:32:54 UTC  CROP  P13 P13_c01.jpg scan_box=264,707,378,760 size=700x325
2026-12-02 08:32:54 UTC  CROP  P16 P16_c01.jpg scan_box=271,839,712,929 size=700x143
2026-12-02 08:32:54 UTC  CROP  P18 P18_c01.jpg scan_box=847,909,1319,979 size=700x104
2026-12-02 08:32:54 UTC  CROP  P19 P19_c01.jpg scan_box=409,987,609,1092 size=700x368
2026-12-02 08:32:54 UTC  CROP  P22 P22_c01.jpg scan_box=521,1281,790,1370 size=700x232
2026-12-02 08:32:54 UTC  CROP  P23 P23_c01.jpg scan_box=782,1385,1182,1491 size=700x186
2026-12-02 08:32:55 UTC  CROP  P24 P24_c01.jpg scan_box=535,1543,604,1613 size=690x700 on=G04
2026-12-02 08:34:12 UTC  CROP  P05 P05_c03.jpg scan_box=928,128,1164,184 size=700x166
2026-12-02 08:34:12 UTC  CROP  P18 P18_c02.jpg scan_box=266,1041,323,1099 size=688x700
2026-12-02 08:34:12 UTC  CROP  X01 X01_c01.jpg scan_box=536,1543,604,1613 size=680x700 on=G04
2026-12-02 08:35:00 UTC  READINGS  places=15 letters=30 seen_sha256=7cae6d68c0d85b86485bd45a4990212e96c2bea0736eb1b6ec14d1d81c19188d
2026-12-02 08:37:33 UTC  APPLY  places=15 changed=9 page_sha256=231243da7a0fab6466e0b41339894486cba7d04c775d400b5aee12480f17045c answers_sha256=ece57d7d5c54bddfe1c8dca02f91824388c58c436bd542c8fe258625bbdb5d0e unknown_commands=0
2026-12-02 08:37:34 UTC  DONE  all conditions hold
2026-12-02 09:17:10 UTC  DONE  all conditions hold
```
