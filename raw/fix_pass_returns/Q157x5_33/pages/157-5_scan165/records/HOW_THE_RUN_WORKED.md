# How the run worked: Q157x5_33_157-5_165

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_33_157-5_165

Page: cote 157-5, scan 165. Written by tools/done.py from out/progress.log, 2026-12-03 15:48:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:19 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=25
2026-12-03 15:42:47 UTC  CROP  P01 P01_c01.jpg scan_box=699,29,779,90 size=700x534
2026-12-03 15:42:48 UTC  CROP  P02 P02_c01.jpg scan_box=586,294,837,385 size=700x254
2026-12-03 15:42:48 UTC  CROP  P03 P03_c01.jpg scan_box=672,462,935,555 size=700x248
2026-12-03 15:42:48 UTC  CROP  P04 P04_c01.jpg scan_box=1038,650,1570,741 size=700x120
2026-12-03 15:42:48 UTC  CROP  P05 P05_c01.jpg scan_box=1281,692,1395,791 size=700x608
2026-12-03 15:42:49 UTC  CROP  P06 P06_c01.jpg scan_box=250,875,510,972 size=700x261
2026-12-03 15:42:49 UTC  CROP  P12 P12_c01.jpg scan_box=603,1597,752,1684 size=700x409
2026-12-03 15:42:49 UTC  CROP  P15 P15_c01.jpg scan_box=1331,1492,1652,1598 size=700x231
2026-12-03 15:42:49 UTC  CROP  P18 P18_c01.jpg scan_box=715,1851,1543,1973 size=700x103
2026-12-03 15:42:50 UTC  CROP  P25 P25_c01.jpg scan_box=1064,2253,1261,2344 size=700x323
2026-12-03 15:42:50 UTC  CROP  P26 P26_c01.jpg scan_box=15,115,191,255 size=700x557 on=page.jpg
2026-12-03 15:42:50 UTC  CROP  P27 P27_c01.jpg scan_box=19,497,287,1281 size=239x700 on=page.jpg
2026-12-03 15:42:50 UTC  CROP  P29 P29_c01.jpg scan_box=51,1727,470,2193 size=629x700 on=page.jpg
2026-12-03 15:44:55 UTC  READINGS  places=13 letters=13 seen_sha256=d56d2a2e84149b429bb3e5844573142727688b7dffe1207bb2e6f7c33451bb63
2026-12-03 15:46:08 UTC  CROP  P25 P25_c02.jpg scan_box=1023,2244,1428,2355 size=700x192
2026-12-03 15:46:08 UTC  CROP  P27 P27_c02.jpg scan_box=59,632,299,1051 size=401x700 on=page.jpg
2026-12-03 15:46:09 UTC  CROP  X01 X01_c01.jpg scan_box=1453,79,1626,160 size=700x328 on=G01
2026-12-03 15:46:09 UTC  CROP  X02 X02_c01.jpg scan_box=535,661,735,717 size=700x196 on=G03
2026-12-03 15:48:59 UTC  APPLY  places=13 changed=13 page_sha256=df385e7d86ef422acfbc65bceaf2568931ade2e09cf3cdba7f5fbd16f640214f answers_sha256=6252ffdec18c7f4846415c3aa00cc4c30502f11bce99f82afe6a8a039af042d5 unknown_commands=0
2026-12-03 15:48:59 UTC  DONE  all conditions hold
```
