# How the run worked: Q58_01_58_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_01_58_035

Page: cote 58, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 09:54:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:34:42 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=20
2026-12-02 09:36:08 UTC  CROP  P01 P01_c01.jpg scan_box=623,85,792,142 size=700x236
2026-12-02 09:36:08 UTC  CROP  P02 P02_c01.jpg scan_box=849,77,1208,166 size=700x174
2026-12-02 09:36:09 UTC  CROP  P03 P03_c01.jpg scan_box=296,161,410,225 size=700x393
2026-12-02 09:36:09 UTC  CROP  P04 P04_c01.jpg scan_box=811,157,899,232 size=700x597
2026-12-02 09:36:09 UTC  CROP  P05 P05_c01.jpg scan_box=404,464,699,573 size=700x259
2026-12-02 09:36:09 UTC  CROP  P06 P06_c01.jpg scan_box=953,609,1171,667 size=700x186
2026-12-02 09:36:09 UTC  CROP  P08 P08_c01.jpg scan_box=1435,603,1569,679 size=700x397
2026-12-02 09:36:09 UTC  CROP  P09 P09_c01.jpg scan_box=421,881,784,1103 size=700x428
2026-12-02 09:36:10 UTC  CROP  P09 P09_c02.jpg scan_box=818,878,1067,1090 size=700x596
2026-12-02 09:36:10 UTC  CROP  P09 P09_c03.jpg scan_box=1102,875,1575,1102 size=700x336
2026-12-02 09:36:10 UTC  CROP  P10 P10_c01.jpg scan_box=736,1199,883,1275 size=700x362
2026-12-02 09:36:10 UTC  CROP  P11 P11_c01.jpg scan_box=442,1440,514,1515 size=672x700
2026-12-02 09:36:11 UTC  CROP  P12 P12_c01.jpg scan_box=368,1547,515,1634 size=700x414 on=G05
2026-12-02 09:36:11 UTC  CROP  P13 P13_c01.jpg scan_box=656,1482,962,1556 size=700x169
2026-12-02 09:36:11 UTC  CROP  P13 P13_c02.jpg scan_box=839,1528,1527,1585 size=700x58
2026-12-02 09:36:11 UTC  CROP  P14 P14_c01.jpg scan_box=1036,1485,1656,1547 size=700x70
2026-12-02 09:36:11 UTC  CROP  P14 P14_c02.jpg scan_box=1081,1607,1351,1684 size=700x200
2026-12-02 09:36:12 UTC  CROP  P15 P15_c01.jpg scan_box=495,1693,730,1754 size=700x182
2026-12-02 09:36:12 UTC  CROP  P16 P16_c01.jpg scan_box=1188,1692,1666,1767 size=700x110
2026-12-02 09:36:12 UTC  CROP  P17 P17_c01.jpg scan_box=462,1772,580,1869 size=700x575
2026-12-02 09:36:12 UTC  CROP  P18 P18_c01.jpg scan_box=1190,1738,1640,1861 size=700x191
2026-12-02 09:36:13 UTC  CROP  P19 P19_c01.jpg scan_box=430,1945,563,2017 size=700x379
2026-12-02 09:36:13 UTC  CROP  P20 P20_c01.jpg scan_box=1368,1923,1469,2016 size=700x645
2026-12-02 09:37:58 UTC  READINGS  places=19 letters=38 seen_sha256=a250dc6e244622b82d9151831d6e0d5f8c521fb8c652bb70ecb86ebd5c088a2d
2026-12-02 09:40:48 UTC  CROP  X01 X01_c01.jpg scan_box=638,416,826,477 size=700x227 on=G02
2026-12-02 09:40:49 UTC  CROP  X02 X02_c01.jpg scan_box=669,793,875,866 size=700x248 on=G03
2026-12-02 09:42:34 UTC  APPLY  places=19 changed=11 page_sha256=6d24721497304a78ce5832fed3127a63a623b6c0ed431da6a6134dcda2d51ff3 answers_sha256=55beb0e7817499469a32e10b33ce9474f70e1811a9c75877be574f2207c171aa unknown_commands=0
2026-12-02 09:42:34 UTC  DONE  all conditions hold
2026-12-02 09:54:07 UTC  DONE  all conditions hold
```
