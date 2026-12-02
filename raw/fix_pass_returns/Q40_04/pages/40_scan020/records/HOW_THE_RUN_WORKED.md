# How the run worked: Q40_04_40_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_04_40_020

Page: cote 40, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:43:10 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=30
2026-12-02 11:45:19 UTC  CROP  P02 P02_c01.jpg scan_box=1115,82,1535,168 size=700x143
2026-12-02 11:45:20 UTC  CROP  P03 P03_c01.jpg scan_box=559,170,733,270 size=700x402
2026-12-02 11:45:20 UTC  CROP  P08 P08_c01.jpg scan_box=282,787,646,897 size=700x212
2026-12-02 11:45:20 UTC  CROP  P09 P09_c01.jpg scan_box=1162,766,1488,867 size=700x217
2026-12-02 11:45:20 UTC  CROP  P10 P10_c01.jpg scan_box=1554,767,1709,869 size=700x461
2026-12-02 11:45:20 UTC  CROP  P11 P11_c01.jpg scan_box=484,926,599,991 size=700x396
2026-12-02 11:45:20 UTC  CROP  P12 P12_c01.jpg scan_box=853,938,1497,1088 size=700x163
2026-12-02 11:45:21 UTC  CROP  P13 P13_c01.jpg scan_box=320,1112,750,1205 size=700x151
2026-12-02 11:45:21 UTC  CROP  P14 P14_c01.jpg scan_box=1141,1051,1285,1132 size=700x394
2026-12-02 11:45:21 UTC  CROP  P16 P16_c01.jpg scan_box=563,1294,955,1403 size=700x195
2026-12-02 11:45:21 UTC  CROP  P18 P18_c01.jpg scan_box=1541,1340,1661,1425 size=700x496
2026-12-02 11:45:21 UTC  CROP  P18 P18_c02.jpg scan_box=335,1473,680,1576 size=700x209
2026-12-02 11:45:22 UTC  CROP  P19 P19_c01.jpg scan_box=700,1452,843,1561 size=700x534
2026-12-02 11:46:19 UTC  CROP  P20 P20_c01.jpg scan_box=1547,1411,1684,1501 size=700x460
2026-12-02 11:46:19 UTC  CROP  P20 P20_c02.jpg scan_box=356,1608,460,1680 size=700x485
2026-12-02 11:46:19 UTC  CROP  P21 P21_c01.jpg scan_box=463,1565,1056,1662 size=700x115
2026-12-02 11:46:19 UTC  CROP  P22 P22_c01.jpg scan_box=1084,1537,1521,1630 size=700x149
2026-12-02 11:46:19 UTC  CROP  P25 P25_c01.jpg scan_box=378,1705,930,1940 size=700x298
2026-12-02 11:46:20 UTC  CROP  P26 P26_c01.jpg scan_box=896,1796,1613,1921 size=700x122
2026-12-02 11:46:20 UTC  CROP  P31 P31_c01.jpg scan_box=22,909,325,1494 size=363x700 on=G03
2026-12-02 11:47:34 UTC  READINGS  places=20 letters=38 seen_sha256=55e34018cf209e9476cb28336f4ae40ca5928bb4d04ed705abb2d92d5b05dcff
2026-12-02 11:49:52 UTC  CROP  P18 P18_c03.jpg scan_box=652,1384,943,1475 size=700x219
2026-12-02 11:49:52 UTC  CROP  P31 P31_c02.jpg scan_box=23,1089,249,1391 size=524x700 on=G03
2026-12-02 11:52:19 UTC  APPLY  places=20 changed=4 page_sha256=fcf79f69606b79e3b2019d4334ae31487881c451b0969c1bb1af21849e82632b answers_sha256=5c0db822f991475d3b5a9545e328765ff3c4f87770b286e1f66d4772d0ac3246 unknown_commands=0
2026-12-02 11:52:19 UTC  DONE  all conditions hold
2026-12-02 12:06:51 UTC  DONE  all conditions hold
2026-12-02 12:09:02 UTC  DONE  all conditions hold
```
