# How the run worked: Q8_87_8_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q8_87_8_038

Page: cote 8, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 09:21:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:56:17 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=20
2026-12-02 08:57:59 UTC  CROP  P01 P01_c01.jpg scan_box=1222,19,1627,141 size=700x211
2026-12-02 08:57:59 UTC  CROP  P02 P02_c01.jpg scan_box=1417,202,1620,277 size=700x259
2026-12-02 08:57:59 UTC  CROP  P04 P04_c01.jpg scan_box=731,285,840,354 size=700x443
2026-12-02 08:57:59 UTC  CROP  P05 P05_c01.jpg scan_box=669,348,984,471 size=700x273
2026-12-02 08:58:00 UTC  CROP  P05 P05_c02.jpg scan_box=1229,365,1675,457 size=700x144
2026-12-02 08:58:00 UTC  CROP  P07 P07_c01.jpg scan_box=752,474,879,539 size=700x358
2026-12-02 08:58:00 UTC  CROP  P08 P08_c01.jpg scan_box=1302,490,1667,606 size=700x222
2026-12-02 08:58:00 UTC  CROP  P10 P10_c01.jpg scan_box=635,877,1057,986 size=700x181
2026-12-02 08:58:00 UTC  CROP  P12 P12_c01.jpg scan_box=243,1045,727,1111 size=700x95
2026-12-02 08:58:00 UTC  CROP  P13 P13_c01.jpg scan_box=962,1052,1099,1177 size=700x639
2026-12-02 08:58:01 UTC  CROP  P14 P14_c01.jpg scan_box=626,1150,1086,1326 size=700x268
2026-12-02 08:58:01 UTC  CROP  P16 P16_c01.jpg scan_box=490,1413,669,1487 size=700x289
2026-12-02 08:58:01 UTC  CROP  P17 P17_c01.jpg scan_box=745,1415,1101,1560 size=700x285
2026-12-02 08:58:01 UTC  CROP  P17 P17_c02.jpg scan_box=1248,1457,1554,1561 size=700x238
2026-12-02 08:58:01 UTC  CROP  P18 P18_c01.jpg scan_box=262,1683,895,1772 size=700x98
2026-12-02 08:58:01 UTC  CROP  P19 P19_c01.jpg scan_box=887,1736,1349,1862 size=700x191
2026-12-02 08:58:02 UTC  CROP  P19 P19_c02.jpg scan_box=1104,1901,1492,1991 size=700x162
2026-12-02 08:58:02 UTC  CROP  P20 P20_c01.jpg scan_box=258,2005,369,2091 size=700x542
2026-12-02 08:58:02 UTC  CROP  P22 P22_c01.jpg scan_box=1431,1933,1669,2022 size=700x262 on=G05
2026-12-02 08:59:23 UTC  CROP  X01 X01_c01.jpg scan_box=1231,1930,1672,2022 size=700x146 on=G05
2026-12-02 09:00:03 UTC  READINGS  places=16 letters=31 seen_sha256=bf0f50ea7b4a598650cff5cbb4b2d537cb0f15940fdbbeac71f25645d740db43
2026-12-02 09:03:35 UTC  APPLY  places=16 changed=11 page_sha256=e3dadc957a6c8281aca9d30cef322fa36a9e7c70558b0c2dd2541cadc6bb98de answers_sha256=3560866d3787c50a5a065bf446d25e2289cd41730eb6c840f34f5c001e65b2fe unknown_commands=0
2026-12-02 09:03:36 UTC  DONE-NOT-YET  1 missing
2026-12-02 09:03:53 UTC  CROP  X02 X02_c01.jpg scan_box=456,678,743,743 size=700x159 on=G03
2026-12-02 09:04:12 UTC  APPLY  places=16 changed=11 page_sha256=e3dadc957a6c8281aca9d30cef322fa36a9e7c70558b0c2dd2541cadc6bb98de answers_sha256=3560866d3787c50a5a065bf446d25e2289cd41730eb6c840f34f5c001e65b2fe unknown_commands=0
2026-12-02 09:04:12 UTC  DONE  all conditions hold
2026-12-02 09:21:26 UTC  DONE  all conditions hold
```
