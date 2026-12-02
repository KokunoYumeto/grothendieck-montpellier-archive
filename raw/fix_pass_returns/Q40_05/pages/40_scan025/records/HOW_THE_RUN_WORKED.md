# How the run worked: Q40_05_40_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_05_40_025

Page: cote 40, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 11:59:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:42:08 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=22
2026-12-02 11:43:13 UTC  CROP  P01 P01_c01.jpg scan_box=843,76,1126,152 size=700x188
2026-12-02 11:43:13 UTC  CROP  P02 P02_c01.jpg scan_box=563,171,743,257 size=700x334
2026-12-02 11:43:13 UTC  CROP  P03 P03_c01.jpg scan_box=1331,306,1546,379 size=700x238
2026-12-02 11:43:14 UTC  CROP  P04 P04_c01.jpg scan_box=687,494,832,588 size=700x454
2026-12-02 11:43:17 UTC  CROP  P04 P04_c02.jpg scan_box=905,456,1291,588 size=700x239
2026-12-02 11:43:18 UTC  CROP  P05 P05_c01.jpg scan_box=247,637,384,738 size=700x516
2026-12-02 11:43:18 UTC  CROP  P07 P07_c01.jpg scan_box=1445,731,1518,815 size=608x700
2026-12-02 11:43:19 UTC  CROP  P08 P08_c01.jpg scan_box=726,841,1029,929 size=700x203
2026-12-02 11:43:19 UTC  CROP  P09 P09_c01.jpg scan_box=1241,839,1375,927 size=700x460
2026-12-02 11:43:19 UTC  CROP  P10 P10_c01.jpg scan_box=790,1004,1354,1126 size=700x151
2026-12-02 11:43:19 UTC  CROP  P10 P10_c02.jpg scan_box=308,1165,695,1250 size=700x154
2026-12-02 11:43:20 UTC  CROP  P12 P12_c01.jpg scan_box=645,1271,756,1344 size=700x460
2026-12-02 11:43:20 UTC  CROP  P15 P15_c01.jpg scan_box=1241,1578,1358,1661 size=700x497
2026-12-02 11:43:20 UTC  CROP  P18 P18_c01.jpg scan_box=1041,1847,1500,1951 size=700x159
2026-12-02 11:43:20 UTC  CROP  P20 P20_c01.jpg scan_box=324,2078,484,2168 size=700x394
2026-12-02 11:43:20 UTC  CROP  P22 P22_c01.jpg scan_box=989,2069,1414,2169 size=700x165
2026-12-02 11:43:21 UTC  CROP  P19 P19_c01.jpg scan_box=1300,1966,1425,2054 size=700x493 on=G05
2026-12-02 11:44:43 UTC  READINGS  places=14 letters=28 seen_sha256=636d63eb96d9323020bfaad6d6b48873288bc6a4c370a8700a2fd46b91c95fb3
2026-12-02 11:45:28 UTC  CROP  X01 X01_c01.jpg scan_box=1541,476,1738,544 size=700x242 on=G02
2026-12-02 11:46:35 UTC  APPLY  places=14 changed=3 page_sha256=90bee4c44faf6280790759f6a07f924518c2fc1d8013f4bf2a69615fa28b3891 answers_sha256=da8e97a3005253bdce284b468a4614e66442dce4966ac67aca397a74478789b2 unknown_commands=0
2026-12-02 11:46:35 UTC  DONE  all conditions hold
2026-12-02 11:59:59 UTC  DONE  all conditions hold
```
