# How the run worked: Q1b_62_1_132

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1b_62_1_132

Page: cote 1, scan 132. Written by tools/done.py from out/progress.log, 2026-12-02 13:24:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 6 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:04:50 UTC  PLACES  places=18 pictures=6 his=6 placed_by_map=18
2026-12-02 13:06:54 UTC  CROP  P02 P02_c01.jpg scan_box=1284,322,1601,405 size=700x183
2026-12-02 13:06:55 UTC  CROP  P03 P03_c01.jpg scan_box=586,396,955,469 size=700x138
2026-12-02 13:06:55 UTC  CROP  P05 P05_c01.jpg scan_box=1063,525,1337,586 size=700x156
2026-12-02 13:06:55 UTC  CROP  P06 P06_c01.jpg scan_box=1266,623,1579,694 size=700x159
2026-12-02 13:06:55 UTC  CROP  P07 P07_c01.jpg scan_box=603,687,691,762 size=700x597
2026-12-02 13:06:55 UTC  CROP  P09 P09_c01.jpg scan_box=573,730,922,829 size=700x199
2026-12-02 13:06:56 UTC  CROP  P11 P11_c01.jpg scan_box=931,736,1423,788 size=700x74
2026-12-02 13:06:56 UTC  CROP  P12 P12_c01.jpg scan_box=952,1155,1189,1236 size=700x239
2026-12-02 13:06:56 UTC  CROP  P12 P12_c02.jpg scan_box=1340,1118,1636,1235 size=700x277
2026-12-02 13:06:56 UTC  CROP  P13 P13_c01.jpg scan_box=417,1318,715,1379 size=700x143
2026-12-02 13:06:56 UTC  CROP  P14 P14_c01.jpg scan_box=585,1392,827,1493 size=700x292
2026-12-02 13:06:57 UTC  CROP  P15 P15_c01.jpg scan_box=699,1457,1314,1547 size=700x102
2026-12-02 13:06:57 UTC  CROP  P16 P16_c01.jpg scan_box=742,1531,1165,1608 size=700x127
2026-12-02 13:06:57 UTC  CROP  P17 P17_c01.jpg scan_box=916,1607,1240,1726 size=700x257
2026-12-02 13:06:57 UTC  CROP  P18 P18_c01.jpg scan_box=846,1971,1001,2096 size=700x565
2026-12-02 13:06:58 UTC  CROP  P18 P18_c02.jpg scan_box=1033,1974,1400,2115 size=700x269
2026-12-02 13:06:58 UTC  CROP  P19 P19_c01.jpg scan_box=1325,1440,1583,1538 size=700x266 on=G05
2026-12-02 13:08:09 UTC  CROP  P11 P11_c02.jpg scan_box=1074,1097,1311,1170 size=700x216 on=G05
2026-12-02 13:10:00 UTC  READINGS  places=18 letters=35 seen_sha256=8dea91e4d680faf0d505e10f2904cf58d9beaf75126c7b7fa5dd6859ad4c3dd6
2026-12-02 13:11:57 UTC  CROP  P08 P08_c01.jpg scan_box=682,692,874,756 size=700x233
2026-12-02 13:11:57 UTC  CROP  P17 P17_c02.jpg scan_box=648,1595,841,1725 size=700x472
2026-12-02 13:11:57 UTC  CROP  P18 P18_c03.jpg scan_box=890,1692,1060,1829 size=700x564 on=G05
2026-12-02 13:16:11 UTC  APPLY  places=18 changed=9 page_sha256=528ba48bb9e4518709356bc596f9379404596a738f004bc9d593a2b6dbddf073 answers_sha256=1a74d539374e38141ad988f6ceffc1442e2e5624a687b9bd9be7c0d949907884 unknown_commands=0
2026-12-02 13:16:11 UTC  DONE  all conditions hold
2026-12-02 13:24:15 UTC  DONE  all conditions hold
```
