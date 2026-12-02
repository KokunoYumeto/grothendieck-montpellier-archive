# How the run worked: Q134x2_22_134-2_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_22_134-2_093

Page: cote 134-2, scan 93. Written by tools/done.py from out/progress.log, 2026-12-02 13:31:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 10 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 5 |
| SKELETON | 6 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 8 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:01:33 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=24
2026-12-02 13:02:54 UTC  CROP  P01 P01_c01.jpg scan_box=1455,447,1638,497 size=700x191
2026-12-02 13:02:54 UTC  CROP  P03 P03_c01.jpg scan_box=956,546,1120,600 size=700x230
2026-12-02 13:02:55 UTC  CROP  P05 P05_c01.jpg scan_box=153,647,265,694 size=700x294
2026-12-02 13:02:55 UTC  CROP  P06 P06_c01.jpg scan_box=1420,693,1656,766 size=700x217 on=page.jpg
2026-12-02 13:02:56 UTC  CROP  P08 P08_c01.jpg scan_box=1449,1077,1569,1125 size=700x280
2026-12-02 13:02:57 UTC  CROP  P09 P09_c01.jpg scan_box=363,1123,515,1173 size=700x230
2026-12-02 13:02:57 UTC  CROP  P10 P10_c01.jpg scan_box=1214,1175,1383,1228 size=700x220
2026-12-02 13:02:58 UTC  CROP  P11 P11_c01.jpg scan_box=1424,1172,1656,1236 size=700x193 on=page.jpg
2026-12-02 13:02:58 UTC  CROP  P13 P13_c01.jpg scan_box=1476,1483,1660,1547 size=700x243 on=page.jpg
2026-12-02 13:02:59 UTC  CROP  P14 P14_c01.jpg scan_box=153,1545,276,1597 size=700x296
2026-12-02 13:03:00 UTC  CROP  P15 P15_c01.jpg scan_box=1469,1548,1619,1601 size=700x247
2026-12-02 13:03:00 UTC  CROP  P16 P16_c01.jpg scan_box=1414,1599,1619,1656 size=700x195
2026-12-02 13:03:01 UTC  CROP  P19 P19_c01.jpg scan_box=1323,1847,1601,1906 size=700x149
2026-12-02 13:03:01 UTC  CROP  P20 P20_c01.jpg scan_box=1550,1871,1638,1915 size=700x350
2026-12-02 13:03:02 UTC  CROP  P21 P21_c01.jpg scan_box=741,1919,1007,1971 size=700x137
2026-12-02 13:03:02 UTC  CROP  P22 P22_c01.jpg scan_box=1180,1920,1358,1973 size=700x208
2026-12-02 13:03:03 UTC  CROP  P24 P24_c01.jpg scan_box=1516,2177,1664,2269 size=700x435 on=page.jpg
2026-12-02 13:03:03 UTC  CROP  P25 P25_c01.jpg scan_box=1336,95,1584,183 size=700x248 on=page.jpg
2026-12-02 13:05:37 UTC  READINGS  places=18 letters=18 seen_sha256=7dcafa0c3c87585ec3d56e7f0d37296d74632d4c57a0d3245a057060e8aa771e
2026-12-02 13:08:24 UTC  CROP  X01 X01_c01.jpg scan_box=868,702,1039,754 size=700x213 on=G02
2026-12-02 13:08:25 UTC  CROP  X02 X02_c01.jpg scan_box=143,909,615,973 size=700x95 on=page.jpg
2026-12-02 13:09:57 UTC  APPLY  places=18 changed=13 page_sha256=a717a086400f14d678e801ddb921b33bb53a90aedc594a528d574156470a6d77 answers_sha256=37b9fa6ff4327b3d76d955682ab177c71f39005315acea3357c5fa5727e30745 unknown_commands=0
2026-12-02 13:09:57 UTC  DONE  all conditions hold
2026-12-02 13:31:04 UTC  DONE  all conditions hold
```
