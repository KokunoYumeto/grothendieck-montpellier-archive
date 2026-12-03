# How the run worked: Q157x5_03_157-5_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_03_157-5_017

Page: cote 157-5, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 17:19:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:08:17 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=29
2026-12-03 17:09:15 UTC  CROP  P03 P03_c01.jpg scan_box=824,131,1375,283 size=700x193
2026-12-03 17:09:15 UTC  CROP  P03 P03_c02.jpg scan_box=188,255,776,491 size=700x281
2026-12-03 17:09:15 UTC  CROP  P08 P08_c01.jpg scan_box=268,604,751,724 size=700x174
2026-12-03 17:09:16 UTC  CROP  P09 P09_c01.jpg scan_box=823,692,916,790 size=664x700
2026-12-03 17:09:16 UTC  CROP  P10 P10_c01.jpg scan_box=1021,677,1156,775 size=700x508
2026-12-03 17:09:16 UTC  CROP  P15 P15_c01.jpg scan_box=519,1138,715,1206 size=700x243
2026-12-03 17:09:16 UTC  CROP  P18 P18_c01.jpg scan_box=777,1148,976,1244 size=700x338
2026-12-03 17:09:17 UTC  CROP  P22 P22_c01.jpg scan_box=792,1400,1174,1511 size=700x203
2026-12-03 17:09:17 UTC  CROP  P22 P22_c02.jpg scan_box=1002,1464,1597,1571 size=700x126
2026-12-03 17:09:17 UTC  CROP  P28 P28_c01.jpg scan_box=749,2145,890,2226 size=700x402
2026-12-03 17:11:01 UTC  READINGS  places=8 letters=8 seen_sha256=9875fe20d7b667bf08051060814f0c29dfaff46fb0ca515fa0530f50262195d5
2026-12-03 17:12:18 UTC  CROP  X01 X01_c01.jpg scan_box=1360,1169,1632,1281 size=700x288 on=G03
2026-12-03 17:12:18 UTC  CROP  X02 X02_c01.jpg scan_box=473,1288,635,1405 size=700x506 on=G03
2026-12-03 17:13:45 UTC  APPLY  places=8 changed=7 page_sha256=c1629793b4c4a4a43054bbad0ccc2eec45437fab88048f2ee5a76a410478f98c answers_sha256=6b70e6da7f043a87cb4f44516efb30d0632bffa3f4ebbc7af4fc8fc6a58a72f8 unknown_commands=0
2026-12-03 17:13:45 UTC  DONE  all conditions hold
2026-12-03 17:19:33 UTC  DONE  all conditions hold
```
