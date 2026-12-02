# How the run worked: Q39_03_39_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q39_03_39_017

Page: cote 39, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 2 |

| decided by | places |
|---|---|
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:25:39 UTC  PLACES  places=2 pictures=4 his=0 placed_by_map=8
2026-12-02 09:26:34 UTC  CROP  P01 P01_c01.jpg scan_box=503,16,671,102 size=700x358
2026-12-02 09:26:34 UTC  CROP  P07 P07_c01.jpg scan_box=1314,704,1540,809 size=700x325
2026-12-02 09:26:34 UTC  CROP  X01 X01_c01.jpg scan_box=1232,32,1333,103 size=700x492 on=G01
2026-12-02 09:26:34 UTC  CROP  X02 X02_c01.jpg scan_box=1143,189,1226,263 size=700x624 on=G02
2026-12-02 09:26:34 UTC  CROP  X03 X03_c01.jpg scan_box=182,349,275,429 size=700x602 on=G03
2026-12-02 09:26:34 UTC  CROP  X04 X04_c01.jpg scan_box=729,415,809,494 size=700x691 on=G03
2026-12-02 09:26:35 UTC  CROP  X05 X05_c01.jpg scan_box=1356,488,1630,570 size=700x209 on=G03
2026-12-02 09:26:35 UTC  CROP  X06 X06_c01.jpg scan_box=723,812,812,887 size=700x590 on=G04
2026-12-02 09:32:51 UTC  READINGS  places=2 letters=4 seen_sha256=52134889e6031098274ca1028bc2502c87779a3a013f9ee3524d0e530d21da19
2026-12-02 09:33:56 UTC  APPLY  places=2 changed=7 page_sha256=f692ad1b5ea97ff21e347fd5f6191e4b7a72a77b9646b77a5f43fcf84793846a answers_sha256=0d32bf11790c5492fec5fcc8a3430366378801c3d39bac15bc60ed968d6ee5a4 unknown_commands=0
2026-12-02 09:33:56 UTC  DONE  all conditions hold
2026-12-02 09:48:02 UTC  DONE  all conditions hold
```
