# How the run worked: Q84_02_84_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_02_84_064

Page: cote 84, scan 64. Written by tools/done.py from out/progress.log, 2026-12-02 13:12:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:40:04 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=11
2026-12-02 12:41:36 UTC  CROP  P03 P03_c01.jpg scan_box=714,530,988,702 size=700x439
2026-12-02 12:41:37 UTC  CROP  P03 P03_c02.jpg scan_box=709,641,1107,793 size=700x267
2026-12-02 12:41:37 UTC  CROP  P05 P05_c01.jpg scan_box=1124,882,1297,953 size=700x287
2026-12-02 12:41:38 UTC  CROP  P05 P05_c02.jpg scan_box=1319,865,1663,960 size=700x193
2026-12-02 12:41:38 UTC  CROP  P06 P06_c01.jpg scan_box=934,1166,1005,1241 size=663x700
2026-12-02 12:41:38 UTC  CROP  P06 P06_c02.jpg scan_box=1249,1166,1580,1349 size=700x387
2026-12-02 12:41:39 UTC  CROP  P07 P07_c01.jpg scan_box=644,1381,777,1466 size=700x447
2026-12-02 12:41:39 UTC  CROP  P08 P08_c01.jpg scan_box=968,1438,1652,1541 size=700x105
2026-12-02 12:41:39 UTC  CROP  P09 P09_c01.jpg scan_box=513,1596,1013,1716 size=700x168 on=G05
2026-12-02 12:41:39 UTC  CROP  P10 P10_c01.jpg scan_box=437,1906,641,2010 size=700x357
2026-12-02 12:41:39 UTC  CROP  P10 P10_c02.jpg scan_box=1182,1672,1461,1817 size=700x364
2026-12-02 12:41:40 UTC  CROP  P10 P10_c03.jpg scan_box=1271,1834,1652,1920 size=700x158
2026-12-02 12:41:40 UTC  CROP  P11 P11_c01.jpg scan_box=1113,2079,1625,2273 size=700x265
2026-12-02 12:42:47 UTC  CROP  X01 X01_c01.jpg scan_box=151,290,781,482 size=700x213 on=page.jpg
2026-12-02 12:42:47 UTC  CROP  X02 X02_c01.jpg scan_box=769,290,1383,482 size=700x219 on=page.jpg
2026-12-02 12:42:48 UTC  CROP  P04 P04_c01.jpg scan_box=493,795,809,884 size=700x197
2026-12-02 12:43:19 UTC  READINGS  places=10 letters=20 seen_sha256=d6e6b84773e81692890aca52fa92f6aadf5b0455fdc8f2009c131b1ea1635ffe
2026-12-02 12:44:57 UTC  APPLY  places=10 changed=2 page_sha256=baa8ab6b2751b9faeaa4c062b40040d731bc0a15722578676ee33ebdf64e320c answers_sha256=d199f8e055fb382444c59840683cd03b817e9baa2d381f3c2a8534a3b40641ea unknown_commands=0
2026-12-02 12:44:57 UTC  DONE  all conditions hold
2026-12-02 13:05:24 UTC  DONE  all conditions hold
2026-12-02 13:06:12 UTC  DONE  all conditions hold
2026-12-02 13:12:42 UTC  DONE  all conditions hold
```
