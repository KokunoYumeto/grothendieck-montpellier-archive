# How the run worked: Q134x3_15_134-3_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x3_15_134-3_040

Page: cote 134-3, scan 40. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:00:40 UTC  PLACES  places=9 pictures=8 his=0 placed_by_map=42
2026-12-03 16:01:52 UTC  CROP  P01 P01_c01.jpg scan_box=185,200,300,261 size=700x371
2026-12-03 16:01:52 UTC  CROP  P03 P03_c01.jpg scan_box=1135,69,1571,189 size=700x193
2026-12-03 16:01:53 UTC  CROP  P21 P21_c01.jpg scan_box=527,948,792,1019 size=700x188
2026-12-03 16:01:53 UTC  CROP  P21 P21_c02.jpg scan_box=1441,952,1658,1033 size=700x261
2026-12-03 16:01:53 UTC  CROP  P35 P35_c01.jpg scan_box=358,1891,418,1947 size=700x653
2026-12-03 16:01:53 UTC  CROP  P41 P41_c01.jpg scan_box=1566,2112,1641,2164 size=700x485
2026-12-03 16:01:53 UTC  CROP  P43 P43_c01.jpg scan_box=15,263,336,714 size=498x700 on=page.jpg
2026-12-03 16:01:54 UTC  CROP  P44 P44_c01.jpg scan_box=11,23,236,223 size=700x622 on=page.jpg
2026-12-03 16:01:54 UTC  CROP  P45 P45_c01.jpg scan_box=998,51,1578,231 size=700x217 on=page.jpg
2026-12-03 16:01:54 UTC  CROP  P46 P46_c01.jpg scan_box=47,925,136,1041 size=537x700 on=page.jpg
2026-12-03 16:03:44 UTC  READINGS  places=9 letters=9 seen_sha256=3c8c3d74175dbfced4ff3b027a8fd1f2339e9b48a88e0e91fe9af26ab6af2ab9
2026-12-03 16:05:39 UTC  CROP  P44 P44_c02.jpg scan_box=867,59,938,126 size=700x661 on=G01
2026-12-03 16:05:40 UTC  CROP  X01 X01_c01.jpg scan_box=544,1276,994,1521 size=700x381 on=G05
2026-12-03 16:05:40 UTC  CROP  X02 X02_c01.jpg scan_box=1145,1102,1339,1197 size=700x343 on=G04
2026-12-03 16:08:13 UTC  APPLY  places=9 changed=8 page_sha256=d1a19f558a673880faee269e27e4e722a6c75bf7c02eddb2ccfc33b3df8de458 answers_sha256=4bc98cecf9805dd7de70e8014e145de8c57ab7f950e9c7d5bb95aa0b04e988ce unknown_commands=0
2026-12-03 16:08:13 UTC  DONE  all conditions hold
2026-12-03 16:24:13 UTC  DONE  all conditions hold
```
