# How the run worked: Q4_08_4_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q4_08_4_008

Page: cote 4, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:56 UTC.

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
| a letter | 7 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:39:38 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=22
2026-12-02 11:40:43 UTC  CROP  P01 P01_c01.jpg scan_box=1213,251,1546,328 size=700x162
2026-12-02 11:40:43 UTC  CROP  P02 P02_c01.jpg scan_box=1263,351,1532,426 size=700x195
2026-12-02 11:40:43 UTC  CROP  P02 P02_c02.jpg scan_box=332,424,513,491 size=700x259
2026-12-02 11:40:44 UTC  CROP  P04 P04_c01.jpg scan_box=387,648,462,716 size=700x635
2026-12-02 11:40:44 UTC  CROP  P06 P06_c01.jpg scan_box=1344,728,1635,785 size=700x137
2026-12-02 11:40:44 UTC  CROP  P08 P08_c01.jpg scan_box=985,1000,1380,1076 size=700x135
2026-12-02 11:40:44 UTC  CROP  P09 P09_c01.jpg scan_box=608,1147,716,1211 size=700x415
2026-12-02 11:40:44 UTC  CROP  P10 P10_c01.jpg scan_box=1564,1146,1680,1212 size=700x398
2026-12-02 11:40:44 UTC  CROP  P12 P12_c01.jpg scan_box=258,1433,393,1492 size=700x306
2026-12-02 11:40:44 UTC  CROP  P13 P13_c01.jpg scan_box=1136,1442,1416,1499 size=700x142
2026-12-02 11:40:45 UTC  CROP  P14 P14_c01.jpg scan_box=907,1579,1012,1636 size=700x380
2026-12-02 11:40:45 UTC  CROP  P15 P15_c01.jpg scan_box=1481,1554,1600,1633 size=700x465
2026-12-02 11:40:45 UTC  CROP  P16 P16_c01.jpg scan_box=1579,1581,1680,1636 size=700x381
2026-12-02 11:40:45 UTC  CROP  P17 P17_c01.jpg scan_box=1343,1636,1468,1707 size=700x398
2026-12-02 11:40:45 UTC  CROP  P18 P18_c01.jpg scan_box=1502,1623,1680,1700 size=700x303
2026-12-02 11:40:46 UTC  CROP  P19 P19_c01.jpg scan_box=1566,1665,1680,1719 size=700x332
2026-12-02 11:40:46 UTC  CROP  P22 P22_c01.jpg scan_box=960,1933,1304,2002 size=700x140
2026-12-02 11:47:43 UTC  CROP  P08 P08_c02.jpg scan_box=387,1080,972,1137 size=700x68
2026-12-02 11:47:43 UTC  CROP  P19 P19_c02.jpg scan_box=249,1720,545,1781 size=700x144
2026-12-02 11:47:43 UTC  CROP  X01 X01_c01.jpg scan_box=1496,1789,1583,1861 size=700x579 on=G05
2026-12-02 11:47:59 UTC  CROP  X01 X01_c02.jpg scan_box=1033,1717,1211,1775 size=700x228 on=G05
2026-12-02 11:48:56 UTC  READINGS  places=16 letters=31 seen_sha256=cd868c57e0782bb4ea4bade7880488212f846f28e878b8a5521dd4505807cb8b
2026-12-02 11:52:21 UTC  APPLY  places=16 changed=7 page_sha256=42602ca4196308e76ac949e91f01f958b5afe53986182d43ed4b24c352d4582a answers_sha256=2769f8d81a8794998264a3267e896edbe78ca95228b803a9c986fc0fe276f13e unknown_commands=0
2026-12-02 11:52:22 UTC  DONE  all conditions hold
2026-12-02 12:19:56 UTC  DONE  all conditions hold
```
