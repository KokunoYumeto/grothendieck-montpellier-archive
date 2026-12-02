# How the run worked: Q160_04_160_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q160_04_160_019

Page: cote 160, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 13:41:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:03:02 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=17
2026-12-02 13:04:50 UTC  CROP  P01 P01_c01.jpg scan_box=240,122,335,345 size=298x700
2026-12-02 13:04:50 UTC  CROP  P02 P02_c01.jpg scan_box=1266,15,1601,96 size=700x169
2026-12-02 13:04:51 UTC  CROP  P02 P02_c02.jpg scan_box=771,81,1040,193 size=700x291
2026-12-02 13:04:52 UTC  CROP  P02 P02_c03.jpg scan_box=1114,209,1652,311 size=700x133
2026-12-02 13:04:53 UTC  CROP  P03 P03_c01.jpg scan_box=1057,412,1355,678 size=700x625 on=G02
2026-12-02 13:04:54 UTC  CROP  P06 P06_c01.jpg scan_box=753,560,953,654 size=700x329
2026-12-02 13:04:55 UTC  CROP  P07 P07_c01.jpg scan_box=957,558,1089,647 size=700x472
2026-12-02 13:04:56 UTC  CROP  P08 P08_c01.jpg scan_box=259,689,413,829 size=700x636
2026-12-02 13:04:57 UTC  CROP  P08 P08_c02.jpg scan_box=545,687,800,829 size=700x390
2026-12-02 13:04:58 UTC  CROP  P09 P09_c01.jpg scan_box=906,684,1261,922 size=700x469
2026-12-02 13:04:59 UTC  CROP  P10 P10_c01.jpg scan_box=220,902,724,1015 size=700x157
2026-12-02 13:05:00 UTC  CROP  P11 P11_c01.jpg scan_box=923,938,1350,1042 size=700x170
2026-12-02 13:05:01 UTC  CROP  P12 P12_c01.jpg scan_box=1357,950,1478,1042 size=700x532
2026-12-02 13:05:01 UTC  CROP  P14 P14_c01.jpg scan_box=1081,1340,1653,1463 size=700x151
2026-12-02 13:05:02 UTC  CROP  P14 P14_c02.jpg scan_box=185,1205,414,1341 size=700x416
2026-12-02 13:05:03 UTC  CROP  P15 P15_c01.jpg scan_box=1239,1446,1588,1533 size=700x174
2026-12-02 13:05:04 UTC  CROP  P15 P15_c02.jpg scan_box=897,1465,1210,1752 size=700x642
2026-12-02 13:05:05 UTC  CROP  P15 P15_c03.jpg scan_box=1228,1751,1399,1946 size=614x700
2026-12-02 13:05:06 UTC  CROP  P16 P16_c01.jpg scan_box=300,1710,618,1894 size=700x405
2026-12-02 13:05:07 UTC  CROP  P17 P17_c01.jpg scan_box=715,1801,1193,1887 size=700x126
2026-12-02 13:05:08 UTC  CROP  P18 P18_c01.jpg scan_box=188,1692,709,1996 size=700x408
2026-12-02 13:06:21 UTC  READINGS  places=16 letters=32 seen_sha256=daae3c697e6bf70762a66a9c4226a76b5d6eeb4a777b954295c57e73467b2afc
2026-12-02 13:08:37 UTC  APPLY  places=16 changed=6 page_sha256=59972e481a756a84f63f3acf5549386f0640252660efccf5aedcf653441b6d2b answers_sha256=469bb59603613ac0eb0689fcbe72e320d95a58f1df7bf10fa5c13adfc044df62 unknown_commands=1
2026-12-02 13:08:38 UTC  DONE  all conditions hold
2026-12-02 13:09:11 UTC  APPLY  places=16 changed=6 page_sha256=2eaea535b951521257816dc6c326f9fa351ae118e068963648ff005478e4faaa answers_sha256=47341a540a20b3368e569996bce5b6ee6485c5cd096cfa18e77bac61bd0ab328 unknown_commands=0
2026-12-02 13:09:11 UTC  DONE  all conditions hold
2026-12-02 13:41:33 UTC  DONE  all conditions hold
```
