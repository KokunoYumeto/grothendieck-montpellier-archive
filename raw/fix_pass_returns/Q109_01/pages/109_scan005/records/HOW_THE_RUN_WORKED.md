# How the run worked: Q109_01_109_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q109_01_109_005

Page: cote 109, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 19:43:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| PLAIN | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:35:25 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=9
2026-12-02 19:36:43 UTC  CROP  P01 P01_c01.jpg scan_box=423,438,710,549 size=700x271
2026-12-02 19:36:44 UTC  CROP  P02 P02_c01.jpg scan_box=191,528,294,632 size=693x700 on=G01
2026-12-02 19:36:45 UTC  CROP  P02 P02_c02.jpg scan_box=732,513,1297,664 size=700x187 on=G01
2026-12-02 19:36:46 UTC  CROP  P04 P04_c01.jpg scan_box=75,774,190,871 size=700x590 on=G01
2026-12-02 19:36:46 UTC  CROP  P05 P05_c01.jpg scan_box=938,982,1203,1121 size=700x367
2026-12-02 19:36:47 UTC  CROP  P05 P05_c02.jpg scan_box=470,879,859,1046 size=700x301
2026-12-02 19:36:48 UTC  CROP  P05 P05_c03.jpg scan_box=1291,886,1547,965 size=700x216
2026-12-02 19:36:49 UTC  CROP  P06 P06_c01.jpg scan_box=104,1110,318,1227 size=700x383
2026-12-02 19:36:50 UTC  CROP  P07 P07_c01.jpg scan_box=320,1107,510,1219 size=700x413
2026-12-02 19:38:35 UTC  READINGS  places=7 letters=13 seen_sha256=abcfe58c8ff80eba6d13b10a5207971e4ad9d8ef0146c908456b45bdb4c33bb2
2026-12-02 19:40:25 UTC  CROP  P02 P02_c03.jpg scan_box=855,508,998,648 size=700x685 on=G01
2026-12-02 19:40:25 UTC  CROP  X01 X01_c01.jpg scan_box=59,155,338,315 size=700x401 on=page.jpg
2026-12-02 19:43:04 UTC  APPLY  places=7 changed=3 page_sha256=ad6b1c94081048d2248897e398ca7dc2cb39299c3252fcaa04669c55a683f650 answers_sha256=ba05b060d26e0036a6ed0153f86e333fe57163da99b2cfc7370e35af492c8abd unknown_commands=0
2026-12-02 19:43:04 UTC  DONE  all conditions hold
```
