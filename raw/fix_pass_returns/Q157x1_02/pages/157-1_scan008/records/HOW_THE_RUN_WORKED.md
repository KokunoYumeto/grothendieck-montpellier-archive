# How the run worked: Q157x1_02_157-1_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_02_157-1_008

Page: cote 157-1, scan 8. Written by tools/done.py from out/progress.log, 2026-12-03 18:18:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:15:10 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=15
2026-12-03 18:15:45 UTC  CROP  P01 P01_c01.jpg scan_box=1207,47,1416,121 size=700x248
2026-12-03 18:15:45 UTC  CROP  P02 P02_c01.jpg scan_box=396,120,582,198 size=700x294
2026-12-03 18:15:45 UTC  CROP  P04 P04_c01.jpg scan_box=253,380,418,459 size=700x335
2026-12-03 18:15:45 UTC  CROP  P05 P05_c01.jpg scan_box=702,381,1306,461 size=700x93
2026-12-03 18:15:46 UTC  CROP  P09 P09_c01.jpg scan_box=606,550,804,640 size=700x318
2026-12-03 18:15:46 UTC  CROP  P09 P09_c02.jpg scan_box=831,554,992,764 size=537x700
2026-12-03 18:15:46 UTC  CROP  P11 P11_c01.jpg scan_box=726,1346,1083,1431 size=700x167
2026-12-03 18:15:46 UTC  CROP  P12 P12_c01.jpg scan_box=887,1440,1029,1633 size=515x700
2026-12-03 18:15:46 UTC  CROP  P12 P12_c02.jpg scan_box=896,1624,1034,1767 size=676x700
2026-12-03 18:15:46 UTC  CROP  P15 P15_c01.jpg scan_box=711,2056,935,2164 size=700x338
2026-12-03 18:15:47 UTC  CROP  P15 P15_c02.jpg scan_box=941,2033,1120,2168 size=700x528
2026-12-03 18:16:13 UTC  CROP  P09 P09_c03.jpg scan_box=859,758,983,862 size=700x587 on=page.jpg
2026-12-03 18:16:29 UTC  READINGS  places=8 letters=8 seen_sha256=2a92efb03da36d9ee4917be14da6393eddca7f3c0f71cacbf774c9e0cdd9e908
2026-12-03 18:17:15 UTC  CROP  X01 X01_c01.jpg scan_box=439,2000,553,2068 size=700x418 on=G05
2026-12-03 18:18:01 UTC  APPLY  places=8 changed=7 page_sha256=4e35400063fa0288145c53b2b2ff54e459d6a809c4aa0f7a43ae0c1af81f6c13 answers_sha256=aeafccec9f33c68e34d7f913fe5e2f608d03fe52145c3f8641a4090abdc0ed59 unknown_commands=0
2026-12-03 18:18:01 UTC  DONE  all conditions hold
```
