# How the run worked: Q111_01_111_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q111_01_111_006

Page: cote 111, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 4 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:51:24 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=25
2026-12-02 08:53:06 UTC  CROP  P01 P01_c01.jpg scan_box=1408,136,1690,192 size=700x139
2026-12-02 08:53:07 UTC  CROP  P03 P03_c01.jpg scan_box=1327,203,1594,265 size=700x163
2026-12-02 08:53:07 UTC  CROP  P06 P06_c01.jpg scan_box=208,597,358,684 size=700x406
2026-12-02 08:53:07 UTC  CROP  P06 P06_c02.jpg scan_box=384,608,675,687 size=700x190
2026-12-02 08:53:07 UTC  CROP  P07 P07_c01.jpg scan_box=761,607,832,672 size=700x641
2026-12-02 08:53:07 UTC  CROP  P08 P08_c01.jpg scan_box=1333,605,1519,694 size=700x335
2026-12-02 08:53:07 UTC  CROP  P09 P09_c01.jpg scan_box=492,669,835,762 size=700x190
2026-12-02 08:53:07 UTC  CROP  P09 P09_c02.jpg scan_box=854,666,965,756 size=700x568
2026-12-02 08:53:08 UTC  CROP  P10 P10_c01.jpg scan_box=1119,883,1296,953 size=700x277
2026-12-02 08:53:08 UTC  CROP  P11 P11_c01.jpg scan_box=203,977,288,1025 size=700x395
2026-12-02 08:53:08 UTC  CROP  P12 P12_c01.jpg scan_box=518,1117,610,1276 size=405x700
2026-12-02 08:53:08 UTC  CROP  P12 P12_c02.jpg scan_box=636,1117,729,1269 size=428x700
2026-12-02 08:53:08 UTC  CROP  P12 P12_c03.jpg scan_box=819,1113,928,1269 size=489x700
2026-12-02 08:53:08 UTC  CROP  P13 P13_c01.jpg scan_box=1411,1357,1607,1418 size=700x218
2026-12-02 08:53:09 UTC  CROP  P14 P14_c01.jpg scan_box=441,1425,628,1487 size=700x232
2026-12-02 08:53:09 UTC  CROP  P15 P15_c01.jpg scan_box=811,1496,894,1561 size=700x548
2026-12-02 08:53:09 UTC  CROP  P16 P16_c01.jpg scan_box=197,1556,453,1619 size=700x172
2026-12-02 08:53:09 UTC  CROP  P17 P17_c01.jpg scan_box=840,1554,1147,1632 size=700x178
2026-12-02 08:53:09 UTC  CROP  P18 P18_c01.jpg scan_box=1054,1631,1158,1711 size=700x538
2026-12-02 08:53:09 UTC  CROP  P19 P19_c01.jpg scan_box=1174,1633,1348,1710 size=700x310
2026-12-02 08:53:10 UTC  CROP  P22 P22_c01.jpg scan_box=1509,1856,1689,1912 size=700x218
2026-12-02 08:53:10 UTC  CROP  P24 P24_c01.jpg scan_box=1040,1908,1130,1993 size=700x661
2026-12-02 08:53:10 UTC  CROP  P25 P25_c01.jpg scan_box=1581,1994,1691,2056 size=700x395
2026-12-02 08:54:21 UTC  CROP  P23 P23_c01.jpg scan_box=272,1907,411,1985 size=700x393 on=G05
2026-12-02 08:55:13 UTC  READINGS  places=19 letters=36 seen_sha256=ed93764977bc13bc3960aa6809687545eb5227b2f3ab14ab804eb8f843fc2add
2026-12-02 08:57:49 UTC  APPLY  places=19 changed=9 page_sha256=34414508b69ba1743d3b04b18bf09f54234e8a2b00346230f3a1e36961187ec3 answers_sha256=cf8126a93a38b8b012c692f0bddb18fed185a7f2d6b4b11c81a7da60d11da312 unknown_commands=0
2026-12-02 08:57:49 UTC  DONE  all conditions hold
2026-12-02 09:03:33 UTC  DONE  all conditions hold
```
