# How the run worked: Q154_05_154_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_05_154_070

Page: cote 154, scan 70. Written by tools/done.py from out/progress.log, 2026-12-02 09:08:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:01:59 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=28
2026-12-02 09:02:50 UTC  CROP  P03 P03_c01.jpg scan_box=1537,197,1834,306 size=700x257
2026-12-02 09:02:51 UTC  CROP  P04 P04_c01.jpg scan_box=720,292,899,378 size=700x336
2026-12-02 09:02:51 UTC  CROP  P05 P05_c01.jpg scan_box=1628,306,1800,393 size=700x354
2026-12-02 09:02:51 UTC  CROP  P06 P06_c01.jpg scan_box=841,382,1056,475 size=700x303
2026-12-02 09:02:51 UTC  CROP  P08 P08_c01.jpg scan_box=366,634,671,740 size=700x243
2026-12-02 09:02:51 UTC  CROP  P11 P11_c01.jpg scan_box=238,1353,1084,1437 size=700x70 on=G03
2026-12-02 09:02:51 UTC  CROP  P12 P12_c01.jpg scan_box=1303,1296,1494,1383 size=700x319 on=G03
2026-12-02 09:02:52 UTC  CROP  P13 P13_c01.jpg scan_box=774,1394,1452,1491 size=700x100 on=G03
2026-12-02 09:02:52 UTC  CROP  P14 P14_c01.jpg scan_box=1194,1633,1646,1722 size=700x138 on=G04
2026-12-02 09:02:52 UTC  CROP  P15 P15_c01.jpg scan_box=1355,1661,1704,1799 size=700x277 on=G04
2026-12-02 09:02:52 UTC  CROP  P17 P17_c01.jpg scan_box=1078,1993,1395,2098 size=700x232 on=G04
2026-12-02 09:02:52 UTC  CROP  P18 P18_c01.jpg scan_box=1689,2079,1882,2205 size=700x457 on=G04
2026-12-02 09:02:52 UTC  CROP  P19 P19_c01.jpg scan_box=2273,175,2406,272 size=700x511 on=G01
2026-12-02 09:02:53 UTC  CROP  P20 P20_c01.jpg scan_box=2574,166,2912,296 size=700x269 on=G01
2026-12-02 09:02:53 UTC  CROP  P21 P21_c01.jpg scan_box=2056,619,2266,707 size=700x293 on=G02
2026-12-02 09:02:53 UTC  CROP  P22 P22_c01.jpg scan_box=2484,693,2949,799 size=700x160 on=G02
2026-12-02 09:02:53 UTC  CROP  P23 P23_c01.jpg scan_box=2663,793,2944,900 size=700x267 on=G02
2026-12-02 09:02:53 UTC  CROP  P27 P27_c01.jpg scan_box=2343,1506,2819,1607 size=700x149 on=G03
2026-12-02 09:02:53 UTC  CROP  P28 P28_c01.jpg scan_box=2058,1821,2762,2059 size=700x237
2026-12-02 09:04:07 UTC  READINGS  places=19 letters=33 seen_sha256=14b8b74f54953a8bb156c7801911f6fad3c0de3d4928f1b18d26c021bbfd9357
2026-12-02 09:05:07 UTC  CROP  X01 X01_c01.jpg scan_box=602,1412,808,1497 size=700x289 on=G03
2026-12-02 09:05:07 UTC  CROP  X02 X02_c01.jpg scan_box=2064,697,2609,804 size=700x137 on=G02
2026-12-02 09:05:07 UTC  CROP  P18 P18_c02.jpg scan_box=1771,2113,1845,2200 size=595x700 on=G04
2026-12-02 09:06:44 UTC  APPLY  places=19 changed=17 page_sha256=948033c73906333f57dd627a9ac0abff53885fdf947af7f37c592db23424e72b answers_sha256=8689ffad8ecdc8120a743a9eb2b11139d50a1f4b064797d4e2f3d7d01878c36a unknown_commands=0
2026-12-02 09:06:44 UTC  DONE  all conditions hold
2026-12-02 09:08:21 UTC  DONE  all conditions hold
```
