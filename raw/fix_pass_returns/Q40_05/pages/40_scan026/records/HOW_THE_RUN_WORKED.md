# How the run worked: Q40_05_40_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_05_40_026

Page: cote 40, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 11:59:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:46:36 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=24
2026-12-02 11:48:44 UTC  CROP  P01 P01_c01.jpg scan_box=257,87,358,154 size=700x464
2026-12-02 11:48:44 UTC  CROP  P02 P02_c01.jpg scan_box=950,88,1191,158 size=700x203
2026-12-02 11:48:45 UTC  CROP  P03 P03_c01.jpg scan_box=1452,81,1635,175 size=700x360
2026-12-02 11:48:45 UTC  CROP  P05 P05_c01.jpg scan_box=691,295,814,386 size=700x518
2026-12-02 11:48:45 UTC  CROP  P07 P07_c01.jpg scan_box=1154,567,1641,703 size=700x195
2026-12-02 11:48:45 UTC  CROP  P08 P08_c01.jpg scan_box=1166,703,1483,803 size=700x221
2026-12-02 11:48:45 UTC  CROP  P09 P09_c01.jpg scan_box=1530,711,1749,824 size=700x361
2026-12-02 11:48:45 UTC  CROP  P10 P10_c01.jpg scan_box=602,829,785,901 size=700x275
2026-12-02 11:48:46 UTC  CROP  P11 P11_c01.jpg scan_box=1187,914,1549,1032 size=700x228
2026-12-02 11:48:46 UTC  CROP  P12 P12_c01.jpg scan_box=602,1027,753,1128 size=700x468
2026-12-02 11:48:46 UTC  CROP  P13 P13_c01.jpg scan_box=1169,1142,1575,1249 size=700x184
2026-12-02 11:48:46 UTC  CROP  P14 P14_c01.jpg scan_box=309,1380,761,1505 size=700x194
2026-12-02 11:48:46 UTC  CROP  P15 P15_c01.jpg scan_box=367,1468,818,1560 size=700x143
2026-12-02 11:48:46 UTC  CROP  P15 P15_c02.jpg scan_box=831,1418,1344,1557 size=700x190
2026-12-02 11:48:47 UTC  CROP  P15 P15_c03.jpg scan_box=1326,1444,1756,1568 size=700x202
2026-12-02 11:48:47 UTC  CROP  P16 P16_c01.jpg scan_box=420,1599,515,1677 size=700x575
2026-12-02 11:48:47 UTC  CROP  P17 P17_c01.jpg scan_box=1356,1566,1540,1684 size=700x449
2026-12-02 11:48:47 UTC  CROP  P17 P17_c02.jpg scan_box=387,1709,667,1803 size=700x235
2026-12-02 11:48:47 UTC  CROP  P18 P18_c01.jpg scan_box=806,1697,1052,1803 size=700x302
2026-12-02 11:48:47 UTC  CROP  P20 P20_c01.jpg scan_box=1136,1806,1374,1896 size=700x265
2026-12-02 11:48:48 UTC  CROP  P21 P21_c01.jpg scan_box=378,1894,1003,1996 size=700x114
2026-12-02 11:48:48 UTC  CROP  P23 P23_c01.jpg scan_box=856,2113,994,2191 size=700x396
2026-12-02 11:48:48 UTC  CROP  P26 P26_c01.jpg scan_box=15,1195,311,1422 size=700x537 on=page.jpg
2026-12-02 11:48:48 UTC  CROP  P27 P27_c01.jpg scan_box=187,968,283,1100 size=509x700 on=page.jpg
2026-12-02 11:51:07 UTC  READINGS  places=22 letters=44 seen_sha256=4eae5f80bef7835d4526a47fac0ec59d4e94d4cdf0bf9a4bca90853f5bb53ee7
2026-12-02 11:52:39 UTC  CROP  P15 P15_c04.jpg scan_box=1398,1483,1502,1554 size=700x478
2026-12-02 11:52:39 UTC  CROP  P15 P15_c05.jpg scan_box=1631,1478,1725,1562 size=700x626
2026-12-02 11:57:44 UTC  APPLY  places=22 changed=8 page_sha256=0115d6ec584189c3915bc7ea9e5340d8d88ae539c73f86b81a5368c4f00011ef answers_sha256=ce4353032d3981a258cd3c7210cb0298a3fc812f364e47bcc33584a29de0b5e2 unknown_commands=0
2026-12-02 11:57:44 UTC  DONE  all conditions hold
2026-12-02 11:59:59 UTC  DONE  all conditions hold
```
