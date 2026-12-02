# How the run worked: Q19_05_19_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_05_19_027

Page: cote 19, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 12:32:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:17:54 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=18
2026-12-02 12:18:51 UTC  CROP  P01 P01_c01.jpg scan_box=276,60,856,140 size=700x97 on=page.jpg
2026-12-02 12:18:51 UTC  CROP  P03 P03_c01.jpg scan_box=631,150,701,220 size=700x700
2026-12-02 12:18:52 UTC  CROP  P06 P06_c01.jpg scan_box=706,482,845,570 size=700x443
2026-12-02 12:18:52 UTC  CROP  P07 P07_c01.jpg scan_box=558,575,827,685 size=700x286
2026-12-02 12:18:52 UTC  CROP  P07 P07_c02.jpg scan_box=1115,576,1518,669 size=700x162
2026-12-02 12:18:52 UTC  CROP  P08 P08_c01.jpg scan_box=422,870,570,958 size=700x416
2026-12-02 12:18:52 UTC  CROP  P09 P09_c01.jpg scan_box=1114,880,1247,951 size=700x374
2026-12-02 12:18:53 UTC  CROP  P10 P10_c01.jpg scan_box=315,1092,746,1184 size=700x149
2026-12-02 12:18:53 UTC  CROP  P10 P10_c02.jpg scan_box=715,1098,1395,1172 size=700x76
2026-12-02 12:18:53 UTC  CROP  P12 P12_c01.jpg scan_box=735,1260,857,1358 size=700x562
2026-12-02 12:18:53 UTC  CROP  P14 P14_c01.jpg scan_box=1467,1237,1630,1323 size=700x369
2026-12-02 12:18:53 UTC  CROP  P15 P15_c01.jpg scan_box=802,1414,1147,1494 size=700x162
2026-12-02 12:18:54 UTC  CROP  P17 P17_c01.jpg scan_box=726,1646,793,1725 size=594x700
2026-12-02 12:18:54 UTC  CROP  P19 P19_c01.jpg scan_box=1394,704,1654,1017 size=581x700 on=G02
2026-12-02 12:19:48 UTC  READINGS  places=12 letters=23 seen_sha256=ee7afa2f25f781eea9ccd55b3844db4855ced3f4491b2a8e5b5a3b802e06ea07
2026-12-02 12:22:39 UTC  APPLY  places=12 changed=6 page_sha256=48321cdb2ded676f276d7b7313206d57974a63180f1cf535198753e064119d45 answers_sha256=240819d02b39c6ce2c70ba0e3c3aab2307434615078423c1738c5ddff2421de0 unknown_commands=0
2026-12-02 12:22:39 UTC  DONE  all conditions hold
2026-12-02 12:32:40 UTC  DONE  all conditions hold
```
