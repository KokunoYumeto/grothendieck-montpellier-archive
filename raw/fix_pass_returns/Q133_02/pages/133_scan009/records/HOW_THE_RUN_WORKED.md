# How the run worked: Q133_02_133_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_02_133_009

Page: cote 133, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:52:49 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=16
2026-12-02 12:54:03 UTC  CROP  P02 P02_c01.jpg scan_box=777,114,955,190 size=700x299
2026-12-02 12:54:03 UTC  CROP  P03 P03_c01.jpg scan_box=1154,77,1675,188 size=700x149
2026-12-02 12:54:04 UTC  CROP  P05 P05_c01.jpg scan_box=312,284,457,356 size=700x348
2026-12-02 12:54:04 UTC  CROP  P06 P06_c01.jpg scan_box=1122,288,1409,355 size=700x163
2026-12-02 12:54:04 UTC  CROP  P08 P08_c01.jpg scan_box=451,550,648,631 size=700x288
2026-12-02 12:54:05 UTC  CROP  P09 P09_c01.jpg scan_box=481,760,972,828 size=700x97
2026-12-02 12:54:05 UTC  CROP  P09 P09_c02.jpg scan_box=1160,772,1326,824 size=700x219
2026-12-02 12:54:05 UTC  CROP  P11 P11_c01.jpg scan_box=293,1199,1192,1275 size=700x59
2026-12-02 12:54:05 UTC  CROP  P12 P12_c01.jpg scan_box=1241,1362,1391,1445 size=700x387
2026-12-02 12:54:06 UTC  CROP  P13 P13_c01.jpg scan_box=980,1437,1401,1532 size=700x158
2026-12-02 12:54:06 UTC  CROP  P14 P14_c01.jpg scan_box=1057,1567,1336,1653 size=700x216
2026-12-02 12:54:06 UTC  CROP  P15 P15_c01.jpg scan_box=1297,1618,1419,1741 size=694x700
2026-12-02 12:54:06 UTC  CROP  P16 P16_c01.jpg scan_box=1003,1746,1399,1840 size=700x166
2026-12-02 12:54:07 UTC  CROP  P16 P16_c02.jpg scan_box=1347,1732,1615,1839 size=700x279
2026-12-02 12:54:07 UTC  CROP  P17 P17_c01.jpg scan_box=13,131,352,334 size=700x419 on=G01
2026-12-02 12:54:07 UTC  CROP  P18 P18_c01.jpg scan_box=44,833,392,1184 size=694x700 on=G03
2026-12-02 12:55:06 UTC  CROP  P03 P03_c02.jpg scan_box=970,77,1305,195 size=700x247
2026-12-02 12:55:50 UTC  READINGS  places=15 letters=27 seen_sha256=c30e69a330f0015b0bc2cfbe0fa5507260966eea9ad333a001d27424ebf5cba6
2026-12-02 12:58:27 UTC  CROP  X01 X01_c01.jpg scan_box=436,450,745,549 size=700x224 on=G01
2026-12-02 13:00:07 UTC  APPLY  places=15 changed=10 page_sha256=e228065552000dced8c8cb6b82974d95b3170bcb71dcc048618443699838f17e answers_sha256=de533f2d18a13b7b746a70932dd4713402b7ac4434765fe958914c3ef047ebef unknown_commands=0
2026-12-02 13:00:08 UTC  DONE  all conditions hold
2026-12-02 13:26:40 UTC  APPLY  places=15 changed=10 page_sha256=e228065552000dced8c8cb6b82974d95b3170bcb71dcc048618443699838f17e answers_sha256=bdf10d56470a4103221eb94a9018b8e4b59973beb0611c43ced2ba987f164ae3 unknown_commands=0
2026-12-02 13:26:40 UTC  DONE  all conditions hold
2026-12-02 13:28:06 UTC  DONE  all conditions hold
```
