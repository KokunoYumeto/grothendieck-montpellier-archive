# How the run worked: Q157x2_65_157-2_324

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_65_157-2_324

Page: cote 157-2, scan 324. Written by tools/done.py from out/progress.log, 2026-12-03 15:39:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:35 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=15
2026-12-03 15:35:57 UTC  CROP  P01 P01_c01.jpg scan_box=272,96,461,181 size=700x315
2026-12-03 15:35:57 UTC  CROP  P02 P02_c01.jpg scan_box=818,96,909,179 size=700x638
2026-12-03 15:35:57 UTC  CROP  P03 P03_c01.jpg scan_box=1268,104,1365,174 size=700x505
2026-12-03 15:35:58 UTC  CROP  P04 P04_c01.jpg scan_box=500,187,716,288 size=700x327
2026-12-03 15:35:58 UTC  CROP  P06 P06_c01.jpg scan_box=1100,196,1331,261 size=700x197
2026-12-03 15:35:58 UTC  CROP  P10 P10_c01.jpg scan_box=290,672,417,732 size=700x331
2026-12-03 15:35:58 UTC  CROP  P12 P12_c01.jpg scan_box=443,895,568,967 size=700x403
2026-12-03 15:35:59 UTC  CROP  P13 P13_c01.jpg scan_box=546,1123,987,1188 size=700x103
2026-12-03 15:35:59 UTC  CROP  P13 P13_c02.jpg scan_box=565,1190,1006,1272 size=700x130
2026-12-03 15:36:00 UTC  CROP  P14 P14_c01.jpg scan_box=546,1404,1090,1599 size=700x251
2026-12-03 15:36:00 UTC  CROP  P14 P14_c02.jpg scan_box=1228,1401,1652,1625 size=700x370
2026-12-03 15:36:00 UTC  CROP  P15 P15_c01.jpg scan_box=564,1937,1070,2118 size=700x250 on=G04
2026-12-03 15:37:12 UTC  READINGS  places=9 letters=9 seen_sha256=bc3e365a9dff27d99fe716d4ea64ad649cb733fb22e03da6f2e4539b388bc612
2026-12-03 15:39:47 UTC  APPLY  places=9 changed=6 page_sha256=da25bf0bc53e92c2ea445f130ac4b2e49dc7ff1772dd30a44443f408e49fc922 answers_sha256=d09ee512943ce06a750227c92e7b4de8e2f67078e8357f9d4c0d0fa0c2eb096f unknown_commands=0
2026-12-03 15:39:48 UTC  DONE  all conditions hold
```
