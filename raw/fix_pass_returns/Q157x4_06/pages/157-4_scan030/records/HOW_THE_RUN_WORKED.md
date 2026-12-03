# How the run worked: Q157x4_06_157-4_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_06_157-4_030

Page: cote 157-4, scan 30. Written by tools/done.py from out/progress.log, 2026-12-03 20:16:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 4 |

## Places

11 places listed.

| by choice | places |
|---|---|
| open | 11 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:12:36 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=23
2026-12-03 20:12:48 UTC  CROP  P01 P01_c01.jpg scan_box=365,95,625,196 size=700x272
2026-12-03 20:12:48 UTC  CROP  P07 P07_c01.jpg scan_box=813,572,1093,660 size=700x220
2026-12-03 20:12:48 UTC  CROP  P09 P09_c01.jpg scan_box=1191,638,1536,728 size=700x183
2026-12-03 20:12:48 UTC  CROP  P10 P10_c01.jpg scan_box=748,952,1021,1061 size=700x279
2026-12-03 20:12:48 UTC  CROP  P12 P12_c01.jpg scan_box=1262,1038,1566,1142 size=700x239
2026-12-03 20:12:48 UTC  CROP  P15 P15_c01.jpg scan_box=564,1483,899,1613 size=700x272
2026-12-03 20:12:48 UTC  CROP  P15 P15_c02.jpg scan_box=892,1569,1271,1686 size=700x216
2026-12-03 20:12:48 UTC  CROP  P17 P17_c01.jpg scan_box=282,1891,593,1975 size=700x189
2026-12-03 20:12:48 UTC  CROP  P18 P18_c01.jpg scan_box=287,1934,863,2070 size=700x165
2026-12-03 20:12:49 UTC  CROP  P18 P18_c02.jpg scan_box=750,1927,1213,2086 size=700x240
2026-12-03 20:12:49 UTC  CROP  P19 P19_c01.jpg scan_box=164,2031,780,2179 size=700x168
2026-12-03 20:12:49 UTC  CROP  P21 P21_c01.jpg scan_box=883,2152,1369,2243 size=700x131
2026-12-03 20:12:49 UTC  CROP  P23 P23_c01.jpg scan_box=394,2199,1050,2331 size=700x141
2026-12-03 20:12:49 UTC  CROP  P23 P23_c02.jpg scan_box=1010,2191,1657,2319 size=700x138
2026-12-03 20:14:33 UTC  READINGS  places=11 letters=11 seen_sha256=5d89a4a518c45074bd0d9637f2c8653dbad0970bc71ad3640f006aa35b2c6987
2026-12-03 20:14:37 UTC  CROP-REFUSED  P15 used=14 cap=14
2026-12-03 20:14:37 UTC  CROP-REFUSED  P19 used=14 cap=14
2026-12-03 20:14:37 UTC  CROP-REFUSED  P18 used=14 cap=14
2026-12-03 20:14:37 UTC  CROP-REFUSED  P07 used=14 cap=14
2026-12-03 20:15:14 UTC  APPLY  places=11 changed=2 page_sha256=522326793a6758b5de651849cb7d5d918510dda02811abdd25a29fa9d77d1b72 answers_sha256=b27580019793c6809de65ca32f7af1d6a25d35f311909d192aebdd7d068a55c9 unknown_commands=0
2026-12-03 20:15:14 UTC  DONE  all conditions hold
2026-12-03 20:16:51 UTC  DONE  all conditions hold
```
