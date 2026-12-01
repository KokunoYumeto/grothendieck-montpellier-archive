# How the run worked: FIXA07_43_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA07_43_020

Page: cote 43, scan 20. Written by tools/done.py from out/progress.log, 2026-12-01 10:58:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:21:49 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=0
2026-12-01 10:22:15 UTC  CROP  P01 P01_c01.jpg scan_box=118,61,503,175 size=700x207 on=page.jpg
2026-12-01 10:22:16 UTC  CROP  P01 P01_c02.jpg scan_box=453,61,854,175 size=700x199 on=page.jpg
2026-12-01 10:22:17 UTC  CROP  P01 P01_c03.jpg scan_box=465,255,698,370 size=700x345 on=page.jpg
2026-12-01 10:22:18 UTC  CROP  P01 P01_c04.jpg scan_box=755,266,1045,374 size=700x261 on=page.jpg
2026-12-01 10:22:19 UTC  CROP  P02 P02_c01.jpg scan_box=362,457,549,641 size=700x689 on=page.jpg
2026-12-01 10:22:20 UTC  CROP  P02 P02_c02.jpg scan_box=541,465,1053,629 size=700x224 on=page.jpg
2026-12-01 10:22:21 UTC  CROP  P03 P03_c01.jpg scan_box=522,675,912,820 size=700x260 on=page.jpg
2026-12-01 10:22:22 UTC  CROP  P04 P04_c01.jpg scan_box=450,831,786,950 size=700x248 on=page.jpg
2026-12-01 10:22:36 UTC  CROP  P05 P05_c01.jpg scan_box=459,1007,819,1160 size=700x298 on=G02
2026-12-01 10:22:37 UTC  CROP  P05 P05_c02.jpg scan_box=492,1262,847,1430 size=700x331 on=page.jpg
2026-12-01 10:22:38 UTC  CROP  P05 P05_c03.jpg scan_box=926,1262,1304,1407 size=700x269 on=page.jpg
2026-12-01 10:22:39 UTC  CROP  P06 P06_c01.jpg scan_box=91,1445,408,1594 size=700x329 on=page.jpg
2026-12-01 10:22:40 UTC  CROP  P06 P06_c02.jpg scan_box=484,1457,824,1755 size=700x614 on=page.jpg
2026-12-01 10:22:41 UTC  CROP  P06 P06_c03.jpg scan_box=999,1579,1247,1701 size=700x344 on=page.jpg
2026-12-01 10:22:42 UTC  CROP  P07 P07_c01.jpg scan_box=102,1765,431,1888 size=700x262 on=page.jpg
2026-12-01 10:22:43 UTC  CROP  P07 P07_c02.jpg scan_box=736,1987,1205,2132 size=700x216 on=page.jpg
2026-12-01 10:22:59 UTC  CROP  P04 P04_c02.jpg scan_box=907,827,1095,954 size=700x473 on=page.jpg
2026-12-01 10:23:00 UTC  CROP  P06 P06_c04.jpg scan_box=705,1655,892,1766 size=700x416 on=page.jpg
2026-12-01 10:23:01 UTC  CROP  P07 P07_c03.jpg scan_box=423,1857,755,2010 size=700x323 on=page.jpg
2026-12-01 10:23:02 UTC  CROP  P07 P07_c04.jpg scan_box=1060,1918,1266,2044 size=700x428 on=page.jpg
2026-12-01 10:23:03 UTC  CROP  P01 P01_c05.jpg scan_box=213,266,465,416 size=700x417 on=page.jpg
2026-12-01 10:23:25 UTC  READINGS  places=7 letters=14 seen_sha256=6b41d45164bd0a4af72bc0a04f2126414b5daffeecac1a6082e9f0c69ff8f842
2026-12-01 10:24:21 UTC  APPLY  places=7 changed=7 page_sha256=68243d90025699deb496dcd99c0b109d15be94deae369aaa486259cc612a656e answers_sha256=a2bd9b90cbe2f1b97e7edebad21a2ed46810b75114447a429ff7e2ab309a2a1b unknown_commands=0
2026-12-01 10:24:40 UTC  DONE  all conditions hold
2026-12-01 10:56:56 UTC  DONE  all conditions hold
2026-12-01 10:58:15 UTC  DONE  all conditions hold
```
