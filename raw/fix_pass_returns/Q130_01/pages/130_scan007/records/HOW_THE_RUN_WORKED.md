# How the run worked: Q130_01_130_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_01_130_007

Page: cote 130, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 12:54:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:41:17 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=18
2026-12-02 12:42:14 UTC  CROP  P02 P02_c01.jpg scan_box=761,368,947,474 size=700x399
2026-12-02 12:42:14 UTC  CROP  P03 P03_c01.jpg scan_box=1224,374,1527,440 size=700x152
2026-12-02 12:42:14 UTC  CROP  P03 P03_c02.jpg scan_box=266,478,347,549 size=700x614
2026-12-02 12:42:14 UTC  CROP  P04 P04_c01.jpg scan_box=664,452,896,530 size=700x235
2026-12-02 12:42:14 UTC  CROP  P06 P06_c01.jpg scan_box=1330,481,1418,550 size=700x549
2026-12-02 12:42:14 UTC  CROP  P08 P08_c01.jpg scan_box=1319,579,1549,670 size=700x277
2026-12-02 12:42:15 UTC  CROP  P09 P09_c01.jpg scan_box=596,708,665,751 size=700x436
2026-12-02 12:42:15 UTC  CROP  P10 P10_c01.jpg scan_box=593,783,744,864 size=700x375
2026-12-02 12:42:15 UTC  CROP  P12 P12_c01.jpg scan_box=473,1090,579,1170 size=700x528
2026-12-02 12:42:15 UTC  CROP  P13 P13_c01.jpg scan_box=687,1067,1517,1191 size=700x105
2026-12-02 12:42:15 UTC  CROP  P16 P16_c01.jpg scan_box=716,1439,1032,1505 size=700x146
2026-12-02 12:42:16 UTC  CROP  P17 P17_c01.jpg scan_box=1368,1391,1632,1515 size=700x329
2026-12-02 12:42:16 UTC  CROP  P19 P19_c01.jpg scan_box=15,1373,289,1700 size=587x700 on=page.jpg
2026-12-02 12:43:16 UTC  READINGS  places=12 letters=22 seen_sha256=e0e705d28878b7e4eb3ce2a21991cebb91f1a9e99ad56ee5d1b6e9c2f91e54e1
2026-12-02 12:44:53 UTC  CROP  X01 X01_c01.jpg scan_box=703,1437,848,1512 size=700x362 on=G04
2026-12-02 12:44:53 UTC  CROP  P04 P04_c02.jpg scan_box=1068,585,1278,664 size=700x263 on=G02
2026-12-02 12:46:18 UTC  APPLY  places=12 changed=7 page_sha256=3a1ea2608e0ff37a83b8e51fcbe211432734d36a14b8aae3ffe5a83729abee48 answers_sha256=4c9c0050d94e129abcf9b64dc97e20a32dbe6ea634d68126e52ed009eef2686d unknown_commands=0
2026-12-02 12:46:19 UTC  DONE  all conditions hold
2026-12-02 12:52:40 UTC  APPLY  places=12 changed=7 page_sha256=3a1ea2608e0ff37a83b8e51fcbe211432734d36a14b8aae3ffe5a83729abee48 answers_sha256=92d1c3ed859587540915aff8f31c9b92323f9f01ace14ccca393b330f274867c unknown_commands=0
2026-12-02 12:52:40 UTC  DONE  all conditions hold
2026-12-02 12:54:00 UTC  DONE  all conditions hold
```
