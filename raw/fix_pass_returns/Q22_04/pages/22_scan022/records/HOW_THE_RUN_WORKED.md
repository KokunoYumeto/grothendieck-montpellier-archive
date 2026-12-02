# How the run worked: Q22_04_22_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q22_04_22_022

Page: cote 22, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:02:26 UTC  PLACES  places=20 pictures=7 his=0 placed_by_map=23
2026-12-02 09:03:53 UTC  CROP  P01 P01_c01.jpg scan_box=270,248,347,283 size=700x318
2026-12-02 09:03:53 UTC  CROP  P02 P02_c01.jpg scan_box=851,28,1397,105 size=700x99
2026-12-02 09:03:53 UTC  CROP  P03 P03_c01.jpg scan_box=1006,100,1094,200 size=616x700
2026-12-02 09:03:53 UTC  CROP  P04 P04_c01.jpg scan_box=1552,128,1624,187 size=700x574
2026-12-02 09:03:53 UTC  CROP  P05 P05_c01.jpg scan_box=891,291,1017,382 size=700x506
2026-12-02 09:03:53 UTC  CROP  P06 P06_c01.jpg scan_box=1323,269,1405,362 size=617x700
2026-12-02 09:03:53 UTC  CROP  P08 P08_c01.jpg scan_box=238,495,525,597 size=700x249
2026-12-02 09:03:54 UTC  CROP  P09 P09_c01.jpg scan_box=733,532,1000,592 size=700x157
2026-12-02 09:03:54 UTC  CROP  P10 P10_c01.jpg scan_box=680,606,999,690 size=700x184
2026-12-02 09:03:54 UTC  CROP  P12 P12_c01.jpg scan_box=325,679,951,756 size=700x86
2026-12-02 09:03:54 UTC  CROP  P12 P12_c02.jpg scan_box=1056,680,1663,765 size=700x98
2026-12-02 09:03:54 UTC  CROP  P15 P15_c01.jpg scan_box=1000,845,1225,940 size=700x296
2026-12-02 09:03:54 UTC  CROP  P16 P16_c01.jpg scan_box=827,1114,1545,1188 size=700x72
2026-12-02 09:03:55 UTC  CROP  P17 P17_c01.jpg scan_box=304,1300,886,1388 size=700x106
2026-12-02 09:03:55 UTC  CROP  P18 P18_c01.jpg scan_box=910,1222,1097,1291 size=700x258
2026-12-02 09:03:55 UTC  CROP  P19 P19_c01.jpg scan_box=1066,1768,1230,1830 size=700x265
2026-12-02 09:03:55 UTC  CROP  P21 P21_c01.jpg scan_box=1262,1824,1385,1913 size=700x507
2026-12-02 09:03:55 UTC  CROP  P21 P21_c02.jpg scan_box=1395,1825,1571,1927 size=700x406
2026-12-02 09:03:56 UTC  CROP  P22 P22_c01.jpg scan_box=590,1904,758,1984 size=700x333
2026-12-02 09:03:56 UTC  CROP  P23 P23_c01.jpg scan_box=1342,1916,1653,2024 size=700x243
2026-12-02 09:05:06 UTC  CROP  P01 P01_c02.jpg scan_box=337,244,395,282 size=700x459
2026-12-02 09:05:06 UTC  CROP  P19 P19_c02.jpg scan_box=766,1761,1050,1835 size=700x182
2026-12-02 09:06:11 UTC  READINGS  places=20 letters=39 seen_sha256=c8ce1242be2bc80378e807a38f7c6083baf5426b1dd3e007bab039a9952fdd91
2026-12-02 09:08:29 UTC  CROP  P16 P16_c02.jpg scan_box=239,1154,325,1224 size=700x570
2026-12-02 09:08:29 UTC  CROP  P18 P18_c02.jpg scan_box=387,1704,613,1785 size=700x251 on=G07
2026-12-02 09:08:29 UTC  CROP  X01 X01_c01.jpg scan_box=1164,1060,1369,1133 size=700x249 on=G04
2026-12-02 09:11:03 UTC  APPLY  places=20 changed=8 page_sha256=aec58de905025bed2b7f44e0576e7097efc7618bafac1d83f01f25fa49b239f5 answers_sha256=904b064b51068ee3e755c16488ff80ac522d02bbe1b886ac8f7310d4a886c284 unknown_commands=0
2026-12-02 09:11:03 UTC  DONE  all conditions hold
2026-12-02 09:53:41 UTC  DONE  all conditions hold
```
