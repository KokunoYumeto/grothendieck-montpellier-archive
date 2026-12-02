# How the run worked: Q53s_02_53_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q53s_02_53_029

Page: cote 53, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 16:39:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 12 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:25:36 UTC  PLACES  places=19 pictures=8 his=0 placed_by_map=34
2026-12-02 16:27:13 UTC  CROP  P01 P01_c01.jpg scan_box=602,154,756,237 size=700x377
2026-12-02 16:27:14 UTC  CROP  P03 P03_c01.jpg scan_box=931,251,1036,321 size=700x467
2026-12-02 16:27:14 UTC  CROP  P05 P05_c01.jpg scan_box=289,321,389,381 size=700x420
2026-12-02 16:27:14 UTC  CROP  P06 P06_c01.jpg scan_box=797,290,1027,363 size=700x222
2026-12-02 16:27:14 UTC  CROP  P11 P11_c01.jpg scan_box=1570,654,1689,731 size=700x453
2026-12-02 16:27:14 UTC  CROP  P13 P13_c01.jpg scan_box=239,784,508,855 size=700x185
2026-12-02 16:27:14 UTC  CROP  P15 P15_c01.jpg scan_box=1352,851,1554,914 size=700x218
2026-12-02 16:27:15 UTC  CROP  P18 P18_c01.jpg scan_box=828,1366,1038,1418 size=700x173
2026-12-02 16:27:15 UTC  CROP  P20 P20_c01.jpg scan_box=829,1379,1291,1462 size=700x126
2026-12-02 16:27:15 UTC  CROP  P20 P20_c02.jpg scan_box=1274,1373,1708,1491 size=700x190
2026-12-02 16:27:15 UTC  CROP  P21 P21_c01.jpg scan_box=274,1500,684,1557 size=700x97
2026-12-02 16:27:15 UTC  CROP  P23 P23_c01.jpg scan_box=617,1587,731,1651 size=700x393
2026-12-02 16:27:15 UTC  CROP  P25 P25_c01.jpg scan_box=708,1716,1045,1778 size=700x129
2026-12-02 16:27:16 UTC  CROP  P26 P26_c01.jpg scan_box=1209,1767,1513,1831 size=700x147
2026-12-02 16:27:16 UTC  CROP  P29 P29_c01.jpg scan_box=1477,1827,1674,1879 size=700x185
2026-12-02 16:27:16 UTC  CROP  P29 P29_c02.jpg scan_box=274,1874,824,1942 size=700x87
2026-12-02 16:27:16 UTC  CROP  P30 P30_c01.jpg scan_box=994,1895,1125,1944 size=700x262
2026-12-02 16:27:16 UTC  CROP  P33 P33_c01.jpg scan_box=404,2139,838,2206 size=700x108
2026-12-02 16:27:16 UTC  CROP  P36 P36_c01.jpg scan_box=11,1572,347,1899 size=700x681 on=page.jpg
2026-12-02 16:27:16 UTC  CROP  P37 P37_c01.jpg scan_box=1242,1524,1712,1734 size=700x313 on=G05
2026-12-02 16:27:17 UTC  CROP  X01 X01_c01.jpg scan_box=648,1203,719,1301 size=507x700 on=G04
2026-12-02 16:27:41 UTC  CROP  X01 X01_c02.jpg scan_box=640,1145,1074,1350 size=700x331 on=G04
2026-12-02 16:28:35 UTC  READINGS  places=19 letters=19 seen_sha256=e9c280057d0f64de55c3f11a81ca8106b3efe32c5bdc58fc467a038c977bebb6
2026-12-02 16:35:23 UTC  APPLY  places=19 changed=17 page_sha256=8af664d8eb9d32635be270a30f0509fc117022dc8783ac87902a9c3ba350d292 answers_sha256=0c737c8c95d327bc19082f7f2f7716953f25739d92e4a114b378123037d37fce unknown_commands=1
2026-12-02 16:35:23 UTC  DONE  all conditions hold
2026-12-02 16:37:57 UTC  APPLY  places=19 changed=17 page_sha256=c4880de86d1d0504d743820ce6c568e6034597faef50e74499b78f3acb50ca9a answers_sha256=4d3d11d9ded0739a667645c1dbbede69a06b02a047743ef01fb9c75b507c8abe unknown_commands=0
2026-12-02 16:37:57 UTC  DONE  all conditions hold
2026-12-02 16:39:06 UTC  DONE  all conditions hold
```
