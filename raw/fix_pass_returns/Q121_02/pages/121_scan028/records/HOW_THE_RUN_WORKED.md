# How the run worked: Q121_02_121_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_02_121_028

Page: cote 121, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 09:52:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:45:46 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=6
2026-12-02 09:46:42 UTC  CROP  P01 P01_c01.jpg scan_box=734,56,877,140 size=700x411
2026-12-02 09:46:42 UTC  CROP  P02 P02_c01.jpg scan_box=272,166,515,249 size=700x239
2026-12-02 09:46:42 UTC  CROP  P03 P03_c01.jpg scan_box=518,235,654,316 size=700x417
2026-12-02 09:46:42 UTC  CROP  P04 P04_c01.jpg scan_box=1132,215,1602,294 size=700x118
2026-12-02 09:46:43 UTC  CROP  P04 P04_c02.jpg scan_box=272,319,983,396 size=700x76
2026-12-02 09:46:43 UTC  CROP  P07 P07_c01.jpg scan_box=12,111,272,336 size=700x606
2026-12-02 09:46:43 UTC  CROP  P08 P08_c01.jpg scan_box=24,357,244,539 size=700x579
2026-12-02 09:47:41 UTC  READINGS  places=6 letters=12 seen_sha256=ba5d4dfbf6c817dbb5adbcff0edcb0de26d0561131448c0c2d326cdc0f29666d
2026-12-02 09:48:37 UTC  CROP  P04 P04_c03.jpg scan_box=554,303,626,387 size=600x700
2026-12-02 09:50:19 UTC  APPLY  places=6 changed=4 page_sha256=dc3d2fe5679b3bfcbe64a17e6533ac021f032501b08bd3fbe862268a0ab05091 answers_sha256=466b46ad1d90f1053253840bf991587b16f0116ac99ef15f230231711ab73fa9 unknown_commands=0
2026-12-02 09:50:19 UTC  DONE  all conditions hold
2026-12-02 09:52:22 UTC  DONE  all conditions hold
```
