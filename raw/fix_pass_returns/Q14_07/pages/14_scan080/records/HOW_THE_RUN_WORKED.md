# How the run worked: Q14_07_14_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_07_14_080

Page: cote 14, scan 80. Written by tools/done.py from out/progress.log, 2026-12-02 13:18:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:42:13 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=20
2026-12-02 12:44:40 UTC  CROP  P02 P02_c01.jpg scan_box=956,36,1578,175 size=700x156
2026-12-02 12:44:40 UTC  CROP  P03 P03_c01.jpg scan_box=255,232,568,433 size=700x450
2026-12-02 12:44:40 UTC  CROP  P03 P03_c02.jpg scan_box=573,227,953,440 size=700x392
2026-12-02 12:44:41 UTC  CROP  P06 P06_c01.jpg scan_box=1389,724,1510,795 size=700x411
2026-12-02 12:44:41 UTC  CROP  P07 P07_c01.jpg scan_box=451,833,997,926 size=700x119
2026-12-02 12:44:41 UTC  CROP  P09 P09_c01.jpg scan_box=473,1069,811,1155 size=700x178
2026-12-02 12:44:41 UTC  CROP  P10 P10_c01.jpg scan_box=528,1183,733,1283 size=700x341
2026-12-02 12:44:41 UTC  CROP  P15 P15_c01.jpg scan_box=274,1668,579,1758 size=700x207
2026-12-02 12:44:42 UTC  CROP  P16 P16_c01.jpg scan_box=1160,1626,1391,1700 size=700x224
2026-12-02 12:44:42 UTC  CROP  P17 P17_c01.jpg scan_box=429,1852,776,1960 size=700x218
2026-12-02 12:44:42 UTC  CROP  P17 P17_c02.jpg scan_box=1166,1812,1672,1960 size=700x205
2026-12-02 12:44:42 UTC  CROP  P18 P18_c01.jpg scan_box=760,1967,1085,2048 size=700x174
2026-12-02 12:44:42 UTC  CROP  P20 P20_c01.jpg scan_box=294,2036,440,2125 size=700x427
2026-12-02 12:45:53 UTC  CROP  P02 P02_c02.jpg scan_box=950,45,1060,98 size=700x337
2026-12-02 12:46:24 UTC  READINGS  places=11 letters=21 seen_sha256=6d123b2c51c2c6ea5721b6d89aa1047557f1b67bee55a1f866e621bc0af81ff4
2026-12-02 12:48:00 UTC  CROP  P02 P02_c03.jpg scan_box=1299,43,1378,100 size=700x505
2026-12-02 12:50:38 UTC  APPLY  places=11 changed=6 page_sha256=2f6cf8adf5a4d53fbf713dd5777d0430557b4ba32d5b0139db454aeeca1391e3 answers_sha256=ab0b8ae9f16f8927e228acd9c018009fbdcb67d75f3a2d3394e5d507d8b7ca1d unknown_commands=0
2026-12-02 12:50:39 UTC  DONE  all conditions hold
2026-12-02 13:18:46 UTC  DONE  all conditions hold
```
