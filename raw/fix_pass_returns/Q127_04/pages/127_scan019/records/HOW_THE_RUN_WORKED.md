# How the run worked: Q127_04_127_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q127_04_127_019

Page: cote 127, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:54:04 UTC  PLACES  places=5 pictures=1 his=0 placed_by_map=8
2026-12-02 12:54:45 UTC  CROP  P01 P01_c01.jpg scan_box=205,13,445,157 size=700x420
2026-12-02 12:54:46 UTC  CROP  P01 P01_c02.jpg scan_box=102,197,285,369 size=700x658 on=page.jpg
2026-12-02 12:54:46 UTC  CROP  P05 P05_c01.jpg scan_box=731,129,939,223 size=700x316
2026-12-02 12:54:46 UTC  CROP  P06 P06_c01.jpg scan_box=643,237,977,319 size=700x172
2026-12-02 12:54:46 UTC  CROP  P07 P07_c01.jpg scan_box=1255,247,1499,321 size=700x212
2026-12-02 12:54:47 UTC  CROP  P08 P08_c01.jpg scan_box=528,307,818,393 size=700x208
2026-12-02 12:54:47 UTC  CROP  P08 P08_c02.jpg scan_box=891,304,1282,485 size=700x324
2026-12-02 12:55:36 UTC  READINGS  places=5 letters=10 seen_sha256=0ce48902d8b570b38a61c9135815f6b4b99ca6903e34376916828af5c1680498
2026-12-02 12:56:33 UTC  APPLY  places=5 changed=3 page_sha256=76cc7544710a282a14e223efc8e141dd7a3d2b977b441b38879ad135da6802a4 answers_sha256=35761f2b54b46c01a1d475ba5f497b206b0aa078aba7040b114ba0f01461a3d6 unknown_commands=0
2026-12-02 12:56:34 UTC  DONE  all conditions hold
2026-12-02 13:26:22 UTC  DONE  all conditions hold
```
