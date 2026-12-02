# How the run worked: Q101_04_101_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_04_101_023

Page: cote 101, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 7 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:22 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=23
2026-12-02 11:39:43 UTC  CROP  P02 P02_c01.jpg scan_box=587,253,803,332 size=700x256
2026-12-02 11:39:43 UTC  CROP  P04 P04_c01.jpg scan_box=711,430,1150,490 size=700x96
2026-12-02 11:39:44 UTC  CROP  P04 P04_c02.jpg scan_box=757,485,1120,543 size=700x112
2026-12-02 11:39:44 UTC  CROP  P05 P05_c01.jpg scan_box=567,579,784,657 size=700x252
2026-12-02 11:39:44 UTC  CROP  P07 P07_c01.jpg scan_box=606,774,976,874 size=700x189
2026-12-02 11:39:44 UTC  CROP  P07 P07_c02.jpg scan_box=1084,760,1279,868 size=700x388
2026-12-02 11:39:44 UTC  CROP  P08 P08_c01.jpg scan_box=586,922,839,980 size=700x160
2026-12-02 11:39:45 UTC  CROP  P08 P08_c02.jpg scan_box=592,972,1048,1016 size=700x68
2026-12-02 11:39:45 UTC  CROP  P09 P09_c01.jpg scan_box=1113,1010,1278,1062 size=700x221
2026-12-02 11:39:45 UTC  CROP  P10 P10_c01.jpg scan_box=620,1094,874,1172 size=700x215
2026-12-02 11:39:45 UTC  CROP  P10 P10_c02.jpg scan_box=621,1174,1155,1244 size=700x92
2026-12-02 11:39:46 UTC  CROP  P12 P12_c01.jpg scan_box=1309,1317,1424,1387 size=700x426
2026-12-02 11:39:46 UTC  CROP  P14 P14_c01.jpg scan_box=1098,1416,1173,1488 size=700x672
2026-12-02 11:39:46 UTC  CROP  P15 P15_c01.jpg scan_box=648,1495,948,1590 size=700x222
2026-12-02 11:39:47 UTC  CROP  P19 P19_c01.jpg scan_box=1639,1781,1716,1858 size=700x700
2026-12-02 11:39:47 UTC  CROP  P21 P21_c01.jpg scan_box=1226,2007,1715,2099 size=700x132
2026-12-02 11:39:47 UTC  CROP  P21 P21_c02.jpg scan_box=341,2043,874,2098 size=700x72
2026-12-02 11:39:47 UTC  CROP  P23 P23_c01.jpg scan_box=494,2135,630,2186 size=700x262
2026-12-02 11:39:48 UTC  CROP  P24 P24_c01.jpg scan_box=23,1865,334,2168 size=700x682 on=page.jpg
2026-12-02 11:41:09 UTC  READINGS  places=14 letters=27 seen_sha256=400a190b953b077c79bac9651e24c0a39f0c5baece6504efd7698b90a7c2446f
2026-12-02 11:42:37 UTC  CROP  P04 P04_c03.jpg scan_box=531,480,644,548 size=700x421
2026-12-02 11:42:37 UTC  CROP  P04 P04_c04.jpg scan_box=1464,447,1585,526 size=700x457
2026-12-02 11:44:29 UTC  APPLY  places=14 changed=12 page_sha256=ef879ce477203ccdb805f0c16ba872fc91405826708e21673a5d2ec45cb1f57a answers_sha256=5e178bf5abea29fa15eb6dbdc0144bb07821a6a4645bc2885010d5373201b8c2 unknown_commands=0
2026-12-02 11:44:29 UTC  DONE  all conditions hold
2026-12-02 12:05:48 UTC  DONE  all conditions hold
```
