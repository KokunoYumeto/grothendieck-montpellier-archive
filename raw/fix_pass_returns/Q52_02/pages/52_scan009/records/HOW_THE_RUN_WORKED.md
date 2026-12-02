# How the run worked: Q52_02_52_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q52_02_52_009

Page: cote 52, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:13:29 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=29
2026-12-02 09:14:50 UTC  CROP  P02 P02_c01.jpg scan_box=674,27,922,101 size=700x209
2026-12-02 09:14:51 UTC  CROP  P03 P03_c01.jpg scan_box=1180,104,1523,187 size=700x169
2026-12-02 09:14:51 UTC  CROP  P04 P04_c01.jpg scan_box=893,281,1172,365 size=700x211
2026-12-02 09:14:51 UTC  CROP  P05 P05_c01.jpg scan_box=353,392,533,465 size=700x284
2026-12-02 09:14:51 UTC  CROP  P06 P06_c01.jpg scan_box=525,478,681,553 size=700x337
2026-12-02 09:14:51 UTC  CROP  P07 P07_c01.jpg scan_box=1386,542,1660,628 size=700x220
2026-12-02 09:14:51 UTC  CROP  P11 P11_c01.jpg scan_box=1080,991,1188,1052 size=700x395
2026-12-02 09:14:51 UTC  CROP  P13 P13_c01.jpg scan_box=687,1170,920,1256 size=700x258
2026-12-02 09:14:52 UTC  CROP  P14 P14_c01.jpg scan_box=888,1157,1055,1248 size=700x381
2026-12-02 09:14:52 UTC  CROP  P15 P15_c01.jpg scan_box=976,1149,1256,1247 size=700x245
2026-12-02 09:14:52 UTC  CROP  P19 P19_c01.jpg scan_box=381,1569,674,1672 size=700x246
2026-12-02 09:14:52 UTC  CROP  P20 P20_c01.jpg scan_box=398,1697,503,1768 size=700x473
2026-12-02 09:14:52 UTC  CROP  P21 P21_c01.jpg scan_box=943,1663,1257,1747 size=700x187
2026-12-02 09:14:52 UTC  CROP  P22 P22_c01.jpg scan_box=1297,1642,1606,1743 size=700x229
2026-12-02 09:14:52 UTC  CROP  P23 P23_c01.jpg scan_box=1581,1683,1656,1765 size=640x700
2026-12-02 09:14:53 UTC  CROP  P24 P24_c01.jpg scan_box=400,1759,599,1860 size=700x355
2026-12-02 09:14:53 UTC  CROP  P25 P25_c01.jpg scan_box=772,1751,1096,1843 size=700x199
2026-12-02 09:14:53 UTC  CROP  P26 P26_c01.jpg scan_box=677,1858,927,1930 size=700x202
2026-12-02 09:14:53 UTC  CROP  P27 P27_c01.jpg scan_box=1092,1840,1365,1924 size=700x215
2026-12-02 09:14:53 UTC  CROP  P27 P27_c02.jpg scan_box=1364,1838,1588,1926 size=700x275
2026-12-02 09:14:53 UTC  CROP  P28 P28_c01.jpg scan_box=932,1923,1200,2004 size=700x212
2026-12-02 09:14:54 UTC  CROP  P28 P28_c02.jpg scan_box=1403,1914,1658,2008 size=700x258
2026-12-02 09:16:08 UTC  CROP  P17 P17_c01.jpg scan_box=628,1378,745,1435 size=700x341
2026-12-02 09:16:08 UTC  CROP  P28 P28_c03.jpg scan_box=1199,1929,1430,2000 size=700x215
2026-12-02 09:16:48 UTC  READINGS  places=23 letters=46 seen_sha256=fd4efbd4536418c09ef71a9377e0c9a8032a20768ec8abc3f57794f6d7862dcc
2026-12-02 09:18:46 UTC  CROP  P19 P19_c02.jpg scan_box=394,1610,473,1667 size=700x505
2026-12-02 09:18:47 UTC  CROP  P05 P05_c02.jpg scan_box=743,1268,905,1328 size=700x259 on=G04
2026-12-02 09:21:37 UTC  CROP  X01 X01_c01.jpg scan_box=684,1175,842,1230 size=700x244 on=G03
2026-12-02 09:21:38 UTC  CROP  X02 X02_c01.jpg scan_box=931,1161,1136,1217 size=700x191 on=G03
2026-12-02 09:23:35 UTC  APPLY-STOPPED  out/extra.tsv, row 2: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 09:24:25 UTC  APPLY  places=23 changed=11 page_sha256=237a9248835f97a3a0c37ec4520b4acc4de36c8e3a9e34b91d02237238855595 answers_sha256=c3820f737344b94447ddfb2d5b9938f60653f2671e98826aad612db4bb8cfb2f unknown_commands=0
2026-12-02 09:24:25 UTC  DONE  all conditions hold
2026-12-02 09:49:57 UTC  DONE  all conditions hold
```
