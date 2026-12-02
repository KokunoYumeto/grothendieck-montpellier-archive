# How the run worked: Q130_06_130_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_06_130_041

Page: cote 130, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 13:44:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:59:23 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=12
2026-12-02 13:00:40 UTC  CROP  P01 P01_c01.jpg scan_box=441,129,547,253 size=598x700
2026-12-02 13:00:41 UTC  CROP  P02 P02_c01.jpg scan_box=331,357,734,468 size=700x193
2026-12-02 13:00:41 UTC  CROP  P04 P04_c01.jpg scan_box=627,563,1039,653 size=700x153
2026-12-02 13:00:41 UTC  CROP  P06 P06_c01.jpg scan_box=614,765,703,837 size=700x566
2026-12-02 13:00:42 UTC  CROP  P07 P07_c01.jpg scan_box=927,1236,1252,1333 size=700x209
2026-12-02 13:00:42 UTC  CROP  P10 P10_c01.jpg scan_box=387,1971,763,2097 size=700x235
2026-12-02 13:01:33 UTC  CROP  P01 P01_c02.jpg scan_box=971,140,1190,214 size=700x237
2026-12-02 13:01:55 UTC  READINGS  places=6 letters=11 seen_sha256=64d0142b79e44f04939dadf5454acbd0ccf209578899c1e2dbe1ec5ce33eb539
2026-12-02 13:04:55 UTC  APPLY  places=6 changed=3 page_sha256=b29fe0114b8eff6426af8df4cdc8f7b2ca8ffd03eb332090dce884cca550709d answers_sha256=3822e2d5a60257788d7685c04cf303b625d64f4a2aa756db542d44d0eebae81f unknown_commands=0
2026-12-02 13:04:55 UTC  DONE  all conditions hold
2026-12-02 13:44:02 UTC  DONE  all conditions hold
```
