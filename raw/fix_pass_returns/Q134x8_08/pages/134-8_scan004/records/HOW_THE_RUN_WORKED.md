# How the run worked: Q134x8_08_134-8_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x8_08_134-8_004

Page: cote 134-8, scan 4. Written by tools/done.py from out/progress.log, 2026-12-03 19:05:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:01:28 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=13
2026-12-03 19:02:11 UTC  CROP  P02 P02_c01.jpg scan_box=1331,427,1401,488 size=700x610
2026-12-03 19:02:12 UTC  CROP  P03 P03_c01.jpg scan_box=369,503,778,550 size=700x80
2026-12-03 19:02:14 UTC  CROP  P07 P07_c01.jpg scan_box=745,1114,822,1175 size=700x555
2026-12-03 19:02:15 UTC  CROP  P14 P14_c01.jpg scan_box=31,179,259,371 size=700x589
2026-12-03 19:02:16 UTC  CROP  P15 P15_c01.jpg scan_box=115,578,239,686 size=700x610
2026-12-03 19:03:30 UTC  READINGS  places=5 letters=5 seen_sha256=6cb6314e4474087fdbc54cbb9674e6b34c9c8d19014e8f8b76af70ec22d7e27d
2026-12-03 19:04:23 UTC  CROP  P02 P02_c02.jpg scan_box=1331,376,1402,489 size=440x700
2026-12-03 19:04:24 UTC  CROP  X01 X01_c01.jpg scan_box=709,79,841,163 size=700x445 on=page.jpg
2026-12-03 19:05:47 UTC  APPLY  places=5 changed=5 page_sha256=7b70e164a016e8cc612d5b984c9d6ac28c04491eec3aa4dbc1a610eeda55b4e3 answers_sha256=24664072b0e67f05aa73d785408ac94683aa0791b49f1e573806817702d271e5 unknown_commands=0
2026-12-03 19:05:48 UTC  DONE  all conditions hold
```
