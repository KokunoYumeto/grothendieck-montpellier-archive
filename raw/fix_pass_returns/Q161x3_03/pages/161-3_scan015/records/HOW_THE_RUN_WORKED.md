# How the run worked: Q161x3_03_161-3_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_03_161-3_015

Page: cote 161-3, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 09:49:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:05:19 UTC  PLACES  places=10 pictures=2 his=0 placed_by_map=14
2026-12-02 09:06:24 UTC  CROP  P02 P02_c01.jpg scan_box=302,233,435,300 size=700x353
2026-12-02 09:06:24 UTC  CROP  P02 P02_c02.jpg scan_box=440,249,623,321 size=700x275
2026-12-02 09:06:24 UTC  CROP  P04 P04_c01.jpg scan_box=990,316,1523,380 size=700x84
2026-12-02 09:06:24 UTC  CROP  P05 P05_c01.jpg scan_box=1502,369,1590,414 size=700x358
2026-12-02 09:06:25 UTC  CROP  P06 P06_c01.jpg scan_box=649,441,818,500 size=700x244
2026-12-02 09:06:25 UTC  CROP  P09 P09_c01.jpg scan_box=1343,505,1486,578 size=700x357
2026-12-02 09:06:25 UTC  CROP  P10 P10_c01.jpg scan_box=395,585,713,647 size=700x136
2026-12-02 09:06:25 UTC  CROP  P11 P11_c01.jpg scan_box=1369,573,1666,643 size=700x165
2026-12-02 09:06:25 UTC  CROP  P12 P12_c01.jpg scan_box=272,663,738,723 size=700x90
2026-12-02 09:06:26 UTC  CROP  P13 P13_c01.jpg scan_box=1232,653,1443,725 size=700x239
2026-12-02 09:06:26 UTC  CROP  P14 P14_c01.jpg scan_box=1514,640,1623,706 size=700x424
2026-12-02 09:06:59 UTC  CROP  P06 P06_c02.jpg scan_box=616,432,898,499 size=700x166
2026-12-02 09:07:48 UTC  READINGS  places=10 letters=20 seen_sha256=8fbeed76a1891e1d2f0c71c66598d3407c45d120ba60fd971ea6af6f85226601
2026-12-02 09:11:05 UTC  APPLY  places=10 changed=6 page_sha256=caff3af69f61c2501a2154e401598460339ce347c0b09286fa0efe9adb4f1427 answers_sha256=0a20da37dde3420907fc636cea5307390b243cc6b9653c739299cfd8a930f8fd unknown_commands=0
2026-12-02 09:11:05 UTC  DONE  all conditions hold
2026-12-02 09:44:48 UTC  DONE  all conditions hold
2026-12-02 09:49:51 UTC  DONE  all conditions hold
```
