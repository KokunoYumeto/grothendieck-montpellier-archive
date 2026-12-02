# How the run worked: Q130_02_130_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_02_130_014

Page: cote 130, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 13:14:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:04:42 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=11
2026-12-02 13:06:34 UTC  CROP  P01 P01_c01.jpg scan_box=289,54,798,151 size=700x133
2026-12-02 13:06:34 UTC  CROP  P02 P02_c01.jpg scan_box=553,196,685,253 size=700x302
2026-12-02 13:06:34 UTC  CROP  P03 P03_c01.jpg scan_box=933,188,1452,262 size=700x100
2026-12-02 13:06:35 UTC  CROP  P03 P03_c02.jpg scan_box=305,295,778,386 size=700x135
2026-12-02 13:06:35 UTC  CROP  P04 P04_c01.jpg scan_box=300,426,558,498 size=700x195
2026-12-02 13:06:35 UTC  CROP  P07 P07_c01.jpg scan_box=1433,531,1549,616 size=700x513
2026-12-02 13:06:36 UTC  CROP  P08 P08_c01.jpg scan_box=96,838,701,952 size=700x132
2026-12-02 13:06:36 UTC  CROP  P09 P09_c01.jpg scan_box=464,1166,812,1267 size=700x203
2026-12-02 13:06:36 UTC  CROP  P09 P09_c02.jpg scan_box=789,1245,1325,1365 size=700x157
2026-12-02 13:06:36 UTC  CROP  P10 P10_c01.jpg scan_box=1412,1509,1661,1572 size=700x177
2026-12-02 13:06:37 UTC  CROP  P11 P11_c01.jpg scan_box=1526,1583,1641,1665 size=700x499
2026-12-02 13:08:28 UTC  READINGS  places=8 letters=14 seen_sha256=4ac7b9f6b4f1020b2684ad5e0ce76df87666ca44ec5570cd61f3c2f00b43a2ea
2026-12-02 13:13:49 UTC  APPLY  places=8 changed=5 page_sha256=44b3e5823e33b23a489a05ad01943260b941ceaaee9e71d86392a375eacdb422 answers_sha256=f637f1aada4adb2b2e2d7d0574d2afa08f602be3c1944e234ac7620534e16b80 unknown_commands=0
2026-12-02 13:13:49 UTC  DONE  all conditions hold
2026-12-02 13:14:22 UTC  DONE  all conditions hold
```
