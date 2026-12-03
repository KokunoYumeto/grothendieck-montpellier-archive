# How the run worked: Q57_39_57_288

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_39_57_288

Page: cote 57, scan 288. Written by tools/done.py from out/progress.log, 2026-12-03 15:03:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:00:49 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=14
2026-12-03 15:01:29 UTC  CROP  P03 P03_c01.jpg scan_box=1102,275,1167,358 size=548x700
2026-12-03 15:01:29 UTC  CROP  P04 P04_c01.jpg scan_box=814,395,916,449 size=700x371
2026-12-03 15:01:29 UTC  CROP  P05 P05_c01.jpg scan_box=644,482,728,557 size=700x625
2026-12-03 15:01:29 UTC  CROP  P06 P06_c01.jpg scan_box=832,474,935,550 size=700x517
2026-12-03 15:01:29 UTC  CROP  P09 P09_c01.jpg scan_box=1435,567,1523,650 size=700x660
2026-12-03 15:01:30 UTC  CROP  P11 P11_c01.jpg scan_box=1237,685,1337,763 size=700x546
2026-12-03 15:01:30 UTC  CROP  P13 P13_c01.jpg scan_box=1131,883,1231,938 size=700x385
2026-12-03 15:01:30 UTC  CROP  P14 P14_c01.jpg scan_box=1436,870,1636,943 size=700x256
2026-12-03 15:01:30 UTC  CROP  X01 X01_c01.jpg scan_box=945,577,1006,648 size=601x700 on=G02
2026-12-03 15:01:31 UTC  CROP  X02 X02_c01.jpg scan_box=1486,780,1623,874 size=700x480 on=G03
2026-12-03 15:02:28 UTC  READINGS  places=8 letters=16 seen_sha256=e4cc3f70c959779996a66cf8cf620dfe017eb19ce9c91cc2e3d0145855ade771
2026-12-03 15:03:45 UTC  APPLY  places=8 changed=7 page_sha256=baab09bfbbabc3e32be818788656453127973378a796841899173ddc8e454b8f answers_sha256=c15c571fe5791311f8bcdfa947db4bd98e8e0e7d9372fbb5c9a8446f4b1216cd unknown_commands=0
2026-12-03 15:03:45 UTC  DONE  all conditions hold
```
