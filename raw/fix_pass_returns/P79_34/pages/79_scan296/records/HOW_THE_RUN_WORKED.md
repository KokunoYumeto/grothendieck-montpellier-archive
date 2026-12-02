# How the run worked: P79_34_79_296

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_34_79_296

Page: cote 79, scan 296. Written by tools/done.py from out/progress.log, 2026-12-02 08:16:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:07:43 UTC  PLACES  places=8 pictures=2 his=0 placed_by_map=10
2026-12-02 08:09:09 UTC  CROP  P02 P02_c01.jpg scan_box=195,285,401,410 size=700x425
2026-12-02 08:09:09 UTC  CROP  P03 P03_c01.jpg scan_box=473,275,560,358 size=700x668
2026-12-02 08:09:10 UTC  CROP  P04 P04_c01.jpg scan_box=130,394,228,481 size=700x621
2026-12-02 08:09:10 UTC  CROP  P05 P05_c01.jpg scan_box=472,370,560,449 size=700x628
2026-12-02 08:09:10 UTC  CROP  P06 P06_c01.jpg scan_box=826,247,1064,394 size=700x432
2026-12-02 08:09:10 UTC  CROP  P06 P06_c02.jpg scan_box=1206,238,1540,383 size=700x304
2026-12-02 08:09:10 UTC  CROP  P06 P06_c03.jpg scan_box=1234,358,1578,504 size=700x297
2026-12-02 08:09:10 UTC  CROP  P07 P07_c01.jpg scan_box=310,549,598,699 size=700x365
2026-12-02 08:09:10 UTC  CROP  P09 P09_c01.jpg scan_box=269,990,571,1136 size=700x338
2026-12-02 08:09:11 UTC  CROP  P09 P09_c02.jpg scan_box=808,989,960,1113 size=700x571
2026-12-02 08:09:11 UTC  CROP  P10 P10_c01.jpg scan_box=233,1141,375,1258 size=700x577
2026-12-02 08:09:11 UTC  CROP  P10 P10_c02.jpg scan_box=323,1641,1189,1917 size=700x223 on=page.jpg
2026-12-02 08:11:05 UTC  READINGS  places=8 letters=14 seen_sha256=618e846adf45d1a0f84d4ec3fcbe942b61c48088ca530a37b5d029dd636087fd
2026-12-02 08:13:52 UTC  APPLY  places=8 changed=6 page_sha256=6c04b3d689e4aeca33a05e806d6ef9548456c014bc08a4e142b040e63144a95b answers_sha256=9e60064c7f298764eeb59b69e3c0499d7162736b9c4763b83070921f3a01b205 unknown_commands=0
2026-12-02 08:13:52 UTC  DONE  all conditions hold
2026-12-02 08:16:20 UTC  DONE  all conditions hold
```
