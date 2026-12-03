# How the run worked: Q156x9_22_156-9_107

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_22_156-9_107

Page: cote 156-9, scan 107. Written by tools/done.py from out/progress.log, 2026-12-03 14:43:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 11 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 1 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:36:58 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=20
2026-12-03 14:38:14 UTC  CROP  P01 P01_c01.jpg scan_box=790,206,1192,298 size=700x160
2026-12-03 14:38:14 UTC  CROP  P04 P04_c01.jpg scan_box=1382,446,1676,526 size=700x190
2026-12-03 14:38:14 UTC  CROP  P05 P05_c01.jpg scan_box=845,537,1011,653 size=700x489
2026-12-03 14:38:15 UTC  CROP  P07 P07_c01.jpg scan_box=620,663,893,749 size=700x221
2026-12-03 14:38:15 UTC  CROP  P09 P09_c01.jpg scan_box=638,779,810,852 size=700x297
2026-12-03 14:38:15 UTC  CROP  P10 P10_c01.jpg scan_box=988,913,1258,1035 size=700x316
2026-12-03 14:38:15 UTC  CROP  P11 P11_c01.jpg scan_box=744,1040,1256,1152 size=700x153
2026-12-03 14:38:15 UTC  CROP  P12 P12_c01.jpg scan_box=1182,1259,1431,1333 size=700x208 on=G03
2026-12-03 14:38:15 UTC  CROP  P13 P13_c01.jpg scan_box=1016,1162,1636,1310 size=700x167 on=G03
2026-12-03 14:38:16 UTC  CROP  P15 P15_c01.jpg scan_box=251,1517,958,1643 size=700x125
2026-12-03 14:38:16 UTC  CROP  P16 P16_c01.jpg scan_box=1034,1488,1294,1621 size=700x358
2026-12-03 14:38:16 UTC  CROP  P17 P17_c01.jpg scan_box=1399,1667,1544,1759 size=700x444
2026-12-03 14:38:16 UTC  CROP  P18 P18_c01.jpg scan_box=464,1777,876,1928 size=700x257
2026-12-03 14:38:16 UTC  CROP  P19 P19_c01.jpg scan_box=705,2119,817,2190 size=700x444
2026-12-03 14:38:16 UTC  CROP  P20 P20_c01.jpg scan_box=1229,2166,1613,2251 size=700x155
2026-12-03 14:38:17 UTC  CROP  P21 P21_c01.jpg scan_box=9,1196,349,1694 size=478x700 on=G03
2026-12-03 14:39:19 UTC  CROP  P06 P06_c01.jpg scan_box=1080,544,1325,643 size=700x283
2026-12-03 14:39:19 UTC  CROP  P15 P15_c02.jpg scan_box=658,1532,939,1613 size=700x202
2026-12-03 14:39:20 UTC  CROP  P20 P20_c02.jpg scan_box=988,2177,1240,2237 size=700x167
2026-12-03 14:40:07 UTC  READINGS  places=17 letters=29 seen_sha256=017b4fb7644a7ac033f7c12826af430494c6d586955f6e02656c73fc86843036
2026-12-03 14:40:39 UTC  CROP  P13 P13_c02.jpg scan_box=1441,1171,1618,1247 size=700x301 on=G03
2026-12-03 14:41:51 UTC  CROP  X01 X01_c01.jpg scan_box=910,1518,1027,1602 size=700x503 on=G03
2026-12-03 14:43:37 UTC  APPLY  places=17 changed=14 page_sha256=352ed375cd498df04ff1c80ad84f3e238fe9b91ccac7dca1e617e73cb728618b answers_sha256=5ccd0656c0eb5b2bf133abffe09a4773c474c219aa4c491102299073bf7c4e27 unknown_commands=0
2026-12-03 14:43:38 UTC  DONE  all conditions hold
```
