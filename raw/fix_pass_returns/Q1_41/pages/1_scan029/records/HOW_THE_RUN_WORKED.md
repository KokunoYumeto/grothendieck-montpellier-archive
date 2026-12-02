# How the run worked: Q1_41_1_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_41_1_029

Page: cote 1, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 09:32:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:56:46 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=20
2026-12-02 08:58:08 UTC  CROP  P03 P03_c01.jpg scan_box=580,315,1092,392 size=700x105
2026-12-02 08:58:09 UTC  CROP  P05 P05_c01.jpg scan_box=283,459,808,550 size=700x121
2026-12-02 08:58:09 UTC  CROP  P06 P06_c01.jpg scan_box=282,568,778,616 size=700x68
2026-12-02 08:58:09 UTC  CROP  P07 P07_c01.jpg scan_box=1117,608,1569,725 size=700x181
2026-12-02 08:58:09 UTC  CROP  P08 P08_c01.jpg scan_box=543,693,984,883 size=700x302
2026-12-02 08:58:09 UTC  CROP  P08 P08_c02.jpg scan_box=1317,849,1654,926 size=700x160
2026-12-02 08:58:09 UTC  CROP  P09 P09_c01.jpg scan_box=786,1213,1204,1321 size=700x181
2026-12-02 08:58:10 UTC  CROP  P09 P09_c02.jpg scan_box=1323,1219,1553,1311 size=700x280
2026-12-02 08:58:10 UTC  CROP  P10 P10_c01.jpg scan_box=1233,1749,1547,1837 size=700x196
2026-12-02 08:58:10 UTC  CROP  P11 P11_c01.jpg scan_box=960,1837,1427,1911 size=700x111
2026-12-02 08:58:10 UTC  CROP  P12 P12_c01.jpg scan_box=557,1988,672,2052 size=700x390
2026-12-02 08:58:10 UTC  CROP  P13 P13_c01.jpg scan_box=870,1957,1048,2030 size=700x287
2026-12-02 08:58:10 UTC  CROP  P14 P14_c01.jpg scan_box=1310,1933,1385,1989 size=700x523
2026-12-02 08:58:11 UTC  CROP  P16 P16_c01.jpg scan_box=934,2015,1047,2100 size=700x527
2026-12-02 08:58:11 UTC  CROP  P18 P18_c01.jpg scan_box=621,2072,1056,2196 size=700x200
2026-12-02 08:58:11 UTC  CROP  P20 P20_c01.jpg scan_box=1403,2079,1642,2163 size=700x246
2026-12-02 08:58:11 UTC  CROP  X01 X01_c01.jpg scan_box=1243,388,1413,462 size=700x305 on=G01
2026-12-02 08:59:15 UTC  READINGS  places=16 letters=32 seen_sha256=9763933ce5c03201e6ed80c401032106dcb0b33358313d93578ad2d52a3db98b
2026-12-02 09:00:14 UTC  CROP  P06 P06_c02.jpg scan_box=272,618,565,675 size=700x136
2026-12-02 09:00:15 UTC  CROP  P09 P09_c03.jpg scan_box=1077,1320,1314,1404 size=700x248
2026-12-02 09:00:15 UTC  CROP  P16 P16_c02.jpg scan_box=932,2015,1061,2123 size=700x586
2026-12-02 09:00:15 UTC  CROP  X02 X02_c01.jpg scan_box=287,527,1017,577 size=700x48 on=G01
2026-12-02 09:02:42 UTC  APPLY  places=16 changed=9 page_sha256=55a94429340e0adc0428deebca52f293cafe137a9774a526b1b918e7e88f59ce answers_sha256=4602c7eed7193a6d4e8ece21c784e71912c592b8731eae31dda13a3232f12581 unknown_commands=0
2026-12-02 09:02:42 UTC  DONE  all conditions hold
2026-12-02 09:32:08 UTC  DONE  all conditions hold
```
