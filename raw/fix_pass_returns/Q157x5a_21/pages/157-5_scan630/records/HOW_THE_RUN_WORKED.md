# How the run worked: Q157x5a_21_157-5_630

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_21_157-5_630

Page: cote 157-5, scan 630. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:25:58 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=25
2026-12-03 15:27:16 UTC  CROP  P02 P02_c01.jpg scan_box=598,178,715,243 size=700x389
2026-12-03 15:27:17 UTC  CROP  P02 P02_c02.jpg scan_box=727,158,1022,242 size=700x199
2026-12-03 15:27:17 UTC  CROP  P04 P04_c01.jpg scan_box=924,319,1080,391 size=700x323
2026-12-03 15:27:17 UTC  CROP  P08 P08_c01.jpg scan_box=1025,708,1175,806 size=700x457
2026-12-03 15:27:17 UTC  CROP  P10 P10_c01.jpg scan_box=1341,875,1624,999 size=700x307
2026-12-03 15:27:18 UTC  CROP  P11 P11_c01.jpg scan_box=863,1003,1345,1148 size=700x211 on=G03
2026-12-03 15:27:18 UTC  CROP  P15 P15_c01.jpg scan_box=874,1413,1067,1506 size=700x337
2026-12-03 15:27:18 UTC  CROP  P17 P17_c01.jpg scan_box=809,1474,1094,1594 size=700x295
2026-12-03 15:27:18 UTC  CROP  P18 P18_c01.jpg scan_box=1126,1459,1511,1570 size=700x202
2026-12-03 15:27:19 UTC  CROP  P19 P19_c01.jpg scan_box=1266,1670,1569,1764 size=700x217
2026-12-03 15:27:19 UTC  CROP  P20 P20_c01.jpg scan_box=327,1829,406,1903 size=700x656
2026-12-03 15:27:19 UTC  CROP  P24 P24_c01.jpg scan_box=328,2236,969,2341 size=700x115
2026-12-03 15:27:20 UTC  CROP  P25 P25_c01.jpg scan_box=1102,2203,1335,2291 size=700x264
2026-12-03 15:28:09 UTC  CROP  P19 P19_c02.jpg scan_box=1410,1628,1593,1729 size=700x386
2026-12-03 15:28:54 UTC  READINGS  places=12 letters=12 seen_sha256=dd08aca9847eedb0b4c078517c3f6a61ac0136d9cc2a2935dd00d0f97596c79e
2026-12-03 15:31:03 UTC  CROP  X01 X01_c01.jpg scan_box=877,1556,1420,1690 size=700x173 on=G03
2026-12-03 15:32:04 UTC  APPLY  places=12 changed=10 page_sha256=78674b4aec6d806535da96125ff425e79f8fb51e5aade7195cdf9c0119952ee1 answers_sha256=ceadf5637e1506366e5b28bba273db9a408c22bfa2921e5bbb3a43c4bc508400 unknown_commands=0
2026-12-03 15:32:04 UTC  DONE  all conditions hold
```
