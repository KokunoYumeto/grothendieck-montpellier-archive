# How the run worked: Q85_13_85_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_13_85_070

Page: cote 85, scan 70. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:37:13 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=9
2026-12-02 12:38:51 UTC  CROP  P01 P01_c01.jpg scan_box=105,78,381,208 size=700x330
2026-12-02 12:38:51 UTC  CROP  P01 P01_c02.jpg scan_box=712,81,1267,250 size=700x213
2026-12-02 12:38:51 UTC  CROP  P01 P01_c03.jpg scan_box=408,82,643,250 size=700x500
2026-12-02 12:38:51 UTC  CROP  P02 P02_c01.jpg scan_box=969,414,1540,570 size=700x191
2026-12-02 12:38:52 UTC  CROP  P02 P02_c02.jpg scan_box=92,317,589,436 size=700x168
2026-12-02 12:38:52 UTC  CROP  P03 P03_c01.jpg scan_box=65,565,464,775 size=700x368
2026-12-02 12:38:52 UTC  CROP  P04 P04_c01.jpg scan_box=424,813,809,925 size=700x204
2026-12-02 12:38:52 UTC  CROP  P05 P05_c01.jpg scan_box=707,910,1291,1010 size=700x120
2026-12-02 12:38:52 UTC  CROP  P06 P06_c01.jpg scan_box=411,1056,981,1207 size=700x185
2026-12-02 12:38:53 UTC  CROP  P07 P07_c01.jpg scan_box=208,1204,838,1297 size=700x103
2026-12-02 12:38:53 UTC  CROP  P08 P08_c01.jpg scan_box=654,1288,1278,1399 size=700x125
2026-12-02 12:38:53 UTC  CROP  P08 P08_c02.jpg scan_box=688,1632,1125,1875 size=700x389
2026-12-02 12:38:53 UTC  CROP  P09 P09_c01.jpg scan_box=1256,1891,1645,2119 size=700x410
2026-12-02 12:38:54 UTC  CROP  P10 P10_c01.jpg scan_box=1165,593,1657,735 size=700x202 on=G02
2026-12-02 12:40:14 UTC  READINGS  places=9 letters=18 seen_sha256=85705135d3170ae79e801a35bf7d7128a144cbf17be45f75686a43dc3ba1b204
2026-12-02 12:42:54 UTC  APPLY  places=9 changed=4 page_sha256=e177bb20509c00c5ac286b0341a2c11d6f9e92ae7e1c9d6997198e812b6b146f answers_sha256=512645c316fffbaf297656eaeb841a660ba4e7a8a0bd0850d8436feec9380a8b unknown_commands=0
2026-12-02 12:42:54 UTC  DONE  all conditions hold
2026-12-02 13:03:20 UTC  DONE  all conditions hold
```
