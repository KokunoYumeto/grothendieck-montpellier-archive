# How the run worked: Q101_01_101_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_01_101_008

Page: cote 101, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 6 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:50:07 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=10
2026-12-02 12:50:43 UTC  CROP  P01 P01_c01.jpg scan_box=397,121,568,194 size=700x299
2026-12-02 12:50:43 UTC  CROP  P02 P02_c01.jpg scan_box=1174,122,1433,212 size=700x243
2026-12-02 12:50:43 UTC  CROP  P03 P03_c01.jpg scan_box=605,199,996,298 size=700x177
2026-12-02 12:50:44 UTC  CROP  P04 P04_c01.jpg scan_box=1218,226,1419,302 size=700x265
2026-12-02 12:50:44 UTC  CROP  P05 P05_c01.jpg scan_box=273,373,448,482 size=700x436
2026-12-02 12:50:45 UTC  CROP  P05 P05_c02.jpg scan_box=781,383,1185,490 size=700x185
2026-12-02 12:50:45 UTC  CROP  P06 P06_c01.jpg scan_box=866,489,977,567 size=700x492
2026-12-02 12:50:45 UTC  CROP  P07 P07_c01.jpg scan_box=667,579,833,670 size=700x384
2026-12-02 12:50:45 UTC  CROP  P08 P08_c01.jpg scan_box=826,677,1103,794 size=700x296 on=G01
2026-12-02 12:50:46 UTC  CROP  P08 P08_c02.jpg scan_box=1159,663,1365,777 size=700x387 on=G01
2026-12-02 12:50:46 UTC  CROP  P09 P09_c01.jpg scan_box=303,823,449,903 size=700x384
2026-12-02 12:50:46 UTC  CROP  P10 P10_c01.jpg scan_box=1007,812,1171,895 size=700x354 on=G02
2026-12-02 12:51:31 UTC  READINGS  places=9 letters=18 seen_sha256=8bae41a15109c54cb4964158b72c2f74c37c77f3d1c4aafa275d6dd6fb7f6747
2026-12-02 12:53:31 UTC  APPLY  places=9 changed=4 page_sha256=829fbc6f3b3d8ae5da1151f423acc9eb842d17108bb1c8ce008fb597756e049d answers_sha256=5adfe5f8691152202b58780de08b6e588b5bf715789472c132e9a62471bb80fb unknown_commands=0
2026-12-02 12:53:31 UTC  DONE  all conditions hold
2026-12-02 12:55:14 UTC  DONE  all conditions hold
```
