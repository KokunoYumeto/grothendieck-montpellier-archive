# How the run worked: Q21_05_21_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_05_21_028

Page: cote 21, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 09:16:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 15 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:55:29 UTC  PLACES  places=19 pictures=3 his=0 placed_by_map=23
2026-12-02 08:57:33 UTC  CROP  P01 P01_c01.jpg scan_box=507,230,695,330 size=700x372
2026-12-02 08:57:33 UTC  CROP  P02 P02_c01.jpg scan_box=524,338,610,437 size=608x700
2026-12-02 08:57:33 UTC  CROP  P06 P06_c01.jpg scan_box=1235,465,1360,551 size=700x482
2026-12-02 08:57:33 UTC  CROP  P07 P07_c01.jpg scan_box=1383,469,1495,544 size=700x469
2026-12-02 08:57:33 UTC  CROP  P08 P08_c01.jpg scan_box=1514,461,1627,541 size=700x496
2026-12-02 08:57:33 UTC  CROP  P10 P10_c01.jpg scan_box=697,750,896,870 size=700x422
2026-12-02 08:57:33 UTC  CROP  P10 P10_c02.jpg scan_box=1059,822,1501,905 size=700x131
2026-12-02 08:57:34 UTC  CROP  P11 P11_c01.jpg scan_box=347,958,490,1056 size=700x480
2026-12-02 08:57:34 UTC  CROP  P12 P12_c01.jpg scan_box=646,976,895,1042 size=700x186
2026-12-02 08:57:34 UTC  CROP  P13 P13_c01.jpg scan_box=1210,947,1634,1040 size=700x154
2026-12-02 08:58:09 UTC  CROP  P14 P14_c01.jpg scan_box=397,1068,639,1164 size=700x278
2026-12-02 08:58:10 UTC  CROP  P15 P15_c01.jpg scan_box=372,1194,413,1257 size=456x700
2026-12-02 08:58:10 UTC  CROP  P16 P16_c01.jpg scan_box=521,1177,870,1263 size=700x172
2026-12-02 08:58:10 UTC  CROP  P17 P17_c01.jpg scan_box=592,1305,858,1368 size=700x166
2026-12-02 08:58:10 UTC  CROP  P18 P18_c01.jpg scan_box=929,1290,1194,1361 size=700x188
2026-12-02 08:58:10 UTC  CROP  P19 P19_c01.jpg scan_box=1111,1383,1408,1492 size=700x257
2026-12-02 08:58:10 UTC  CROP  P20 P20_c01.jpg scan_box=670,1496,758,1583 size=700x692
2026-12-02 08:58:11 UTC  CROP  P21 P21_c01.jpg scan_box=1151,1506,1211,1579 size=575x700
2026-12-02 08:58:11 UTC  CROP  P23 P23_c01.jpg scan_box=1092,1781,1201,1847 size=700x424
2026-12-02 08:59:28 UTC  READINGS  places=19 letters=38 seen_sha256=9012318af08c23f8f49c4a2ee5a0390ecf46057de1689dfb37d105f1f8103116
2026-12-02 09:00:51 UTC  CROP  P10 P10_c03.jpg scan_box=1223,748,1456,823 size=700x225
2026-12-02 09:00:51 UTC  CROP  X01 X01_c01.jpg scan_box=333,69,882,215 size=700x186 on=page.jpg
2026-12-02 09:03:21 UTC  APPLY  places=19 changed=3 page_sha256=ce6b5f167b44020bdba13a3046e0fcf5b0f22864ad409c0a1118f8b38badb199 answers_sha256=d4f8ae7421e76edb2c0c85d59f6148aeb9cce667bfaf15a708118f5d4d1a98ed unknown_commands=0
2026-12-02 09:03:21 UTC  DONE  all conditions hold
2026-12-02 09:16:23 UTC  DONE  all conditions hold
```
