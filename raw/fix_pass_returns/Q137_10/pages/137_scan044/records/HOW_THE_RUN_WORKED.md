# How the run worked: Q137_10_137_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_10_137_044

Page: cote 137, scan 44. Written by tools/done.py from out/progress.log, 2026-12-03 12:32:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:28:02 UTC  PLACES  places=15 pictures=8 his=0 placed_by_map=26
2026-12-03 12:29:00 UTC  CROP  P01 P01_c01.jpg scan_box=222,43,519,113 size=700x165
2026-12-03 12:29:00 UTC  CROP  P04 P04_c01.jpg scan_box=511,233,848,317 size=700x174
2026-12-03 12:29:00 UTC  CROP  P06 P06_c01.jpg scan_box=1234,272,1346,333 size=700x381
2026-12-03 12:29:00 UTC  CROP  P08 P08_c01.jpg scan_box=358,642,780,731 size=700x148
2026-12-03 12:29:01 UTC  CROP  P09 P09_c01.jpg scan_box=398,730,780,820 size=700x165
2026-12-03 12:29:01 UTC  CROP  P09 P09_c02.jpg scan_box=627,826,1073,918 size=700x144
2026-12-03 12:29:01 UTC  CROP  P11 P11_c01.jpg scan_box=231,1017,577,1097 size=700x162
2026-12-03 12:29:01 UTC  CROP  P13 P13_c01.jpg scan_box=575,1174,982,1298 size=700x213
2026-12-03 12:29:01 UTC  CROP  P13 P13_c02.jpg scan_box=1068,1133,1497,1242 size=700x178
2026-12-03 12:29:01 UTC  CROP  P17 P17_c01.jpg scan_box=274,1600,494,1690 size=700x286
2026-12-03 12:29:01 UTC  CROP  P18 P18_c01.jpg scan_box=482,1580,901,1662 size=700x137
2026-12-03 12:29:02 UTC  CROP  P19 P19_c01.jpg scan_box=296,1795,743,1910 size=700x180
2026-12-03 12:29:02 UTC  CROP  P20 P20_c01.jpg scan_box=490,1893,834,1990 size=700x197
2026-12-03 12:29:02 UTC  CROP  P20 P20_c02.jpg scan_box=1127,1863,1508,1985 size=700x224 on=page.jpg
2026-12-03 12:29:02 UTC  CROP  P22 P22_c01.jpg scan_box=838,1984,1250,2055 size=700x121
2026-12-03 12:29:02 UTC  CROP  P23 P23_c01.jpg scan_box=385,2053,630,2129 size=700x217
2026-12-03 12:29:02 UTC  CROP  P25 P25_c01.jpg scan_box=572,2120,678,2180 size=700x396
2026-12-03 12:29:03 UTC  CROP  P27 P27_c01.jpg scan_box=46,1698,260,1974 size=543x700 on=G06
2026-12-03 12:30:11 UTC  READINGS  places=15 letters=29 seen_sha256=1785ebfb0fa2e955722d7d207a223efc96ef26a0cfefb027bc124f6b45fb219e
2026-12-03 12:31:04 UTC  CROP  P20 P20_c03.jpg scan_box=1012,1867,1145,1966 size=700x521
2026-12-03 12:32:11 UTC  APPLY  places=15 changed=12 page_sha256=5b230ff2cf7c857630b4167baf502a5752610a438941c64700da92c0c74781a6 answers_sha256=95706c3851f5da559a507fbc03744b3c996363d43117a5a63126e33197691f3a unknown_commands=0
2026-12-03 12:32:11 UTC  DONE  all conditions hold
```
