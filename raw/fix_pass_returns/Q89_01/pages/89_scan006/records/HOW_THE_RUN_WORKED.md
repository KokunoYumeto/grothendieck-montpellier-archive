# How the run worked: Q89_01_89_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q89_01_89_006

Page: cote 89, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:30:00 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=26
2026-12-02 09:31:11 UTC  CROP  P04 P04_c01.jpg scan_box=208,425,352,519 size=700x457
2026-12-02 09:31:12 UTC  CROP  P05 P05_c01.jpg scan_box=457,322,539,490 size=342x700
2026-12-02 09:31:12 UTC  CROP  P05 P05_c02.jpg scan_box=539,420,731,501 size=700x295
2026-12-02 09:31:12 UTC  CROP  P07 P07_c01.jpg scan_box=505,586,879,716 size=700x243
2026-12-02 09:31:13 UTC  CROP  P07 P07_c02.jpg scan_box=887,579,1432,703 size=700x159
2026-12-02 09:31:13 UTC  CROP  P07 P07_c03.jpg scan_box=587,717,918,842 size=700x264
2026-12-02 09:31:13 UTC  CROP  P08 P08_c01.jpg scan_box=655,834,1160,952 size=700x164
2026-12-02 09:31:14 UTC  CROP  P11 P11_c01.jpg scan_box=555,1139,1167,1260 size=700x138
2026-12-02 09:31:14 UTC  CROP  P18 P18_c01.jpg scan_box=659,1594,864,1687 size=700x318
2026-12-02 09:31:15 UTC  CROP  P18 P18_c02.jpg scan_box=957,1598,1325,1714 size=700x221
2026-12-02 09:31:15 UTC  CROP  P19 P19_c01.jpg scan_box=1272,1734,1339,1823 size=527x700
2026-12-02 09:31:16 UTC  CROP  P20 P20_c01.jpg scan_box=1541,1741,1622,1820 size=700x683
2026-12-02 09:31:16 UTC  CROP  P22 P22_c01.jpg scan_box=634,2191,873,2288 size=700x284
2026-12-02 09:31:16 UTC  CROP  P23 P23_c01.jpg scan_box=692,1931,1213,2030 size=700x133
2026-12-02 09:31:17 UTC  CROP  P25 P25_c01.jpg scan_box=1154,2128,1450,2256 size=700x303
2026-12-02 09:31:17 UTC  CROP  P26 P26_c01.jpg scan_box=1525,2146,1657,2295 size=620x700
2026-12-02 09:32:37 UTC  CROP  P22 P22_c02.jpg scan_box=648,1826,877,1925 size=700x303 on=G04
2026-12-02 09:33:20 UTC  READINGS  places=14 letters=28 seen_sha256=0ff0898e5f1fc5e2c7f5a76adc92e6df33a2f78017441f8d98db41d4cd56d0d7
2026-12-02 09:35:48 UTC  APPLY  places=14 changed=6 page_sha256=220d6322f5a07e8cb68357bf636bd2835ccdfee8583cd3fa5231415e296aca0c answers_sha256=9568a3ccf83b52e58a235b79d018d961ffba7dde877c011c43b8e9e01d04f5fb unknown_commands=0
2026-12-02 09:35:48 UTC  DONE  all conditions hold
2026-12-02 09:48:32 UTC  DONE  all conditions hold
2026-12-02 09:53:35 UTC  DONE  all conditions hold
```
