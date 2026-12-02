# How the run worked: Q101_03_101_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_03_101_016

Page: cote 101, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 12:14:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:29:25 UTC  PLACES  places=14 pictures=2 his=0 placed_by_map=18
2026-12-02 11:30:34 UTC  CROP  P01 P01_c01.jpg scan_box=543,98,617,147 size=700x464
2026-12-02 11:30:34 UTC  CROP  P02 P02_c01.jpg scan_box=963,89,1192,175 size=700x263
2026-12-02 11:30:35 UTC  CROP  P02 P02_c02.jpg scan_box=1182,96,1357,188 size=700x368
2026-12-02 11:30:35 UTC  CROP  P04 P04_c01.jpg scan_box=1404,194,1549,263 size=700x333
2026-12-02 11:30:35 UTC  CROP  P05 P05_c01.jpg scan_box=514,264,756,347 size=700x240
2026-12-02 11:30:35 UTC  CROP  P06 P06_c01.jpg scan_box=870,269,980,357 size=700x560
2026-12-02 11:30:35 UTC  CROP  P08 P08_c01.jpg scan_box=1277,275,1443,351 size=700x320
2026-12-02 11:30:36 UTC  CROP  P09 P09_c01.jpg scan_box=533,347,985,412 size=700x101
2026-12-02 11:30:36 UTC  CROP  P10 P10_c01.jpg scan_box=1218,378,1294,441 size=700x580
2026-12-02 11:30:36 UTC  CROP  P12 P12_c01.jpg scan_box=323,523,670,582 size=700x119
2026-12-02 11:30:36 UTC  CROP  P13 P13_c01.jpg scan_box=761,495,999,586 size=700x268
2026-12-02 11:30:36 UTC  CROP  P15 P15_c01.jpg scan_box=770,713,1026,783 size=700x191
2026-12-02 11:30:36 UTC  CROP  P17 P17_c01.jpg scan_box=1245,787,1324,839 size=700x461
2026-12-02 11:30:37 UTC  CROP  P18 P18_c01.jpg scan_box=1442,816,1714,865 size=700x126
2026-12-02 11:33:29 UTC  READINGS  places=14 letters=28 seen_sha256=24cad8713378d37b0c8f65aed03ab07564a7a23c7254a43d543b719d16fbe960
2026-12-02 11:36:21 UTC  CROP  P07 P07_c01.jpg scan_box=1121,283,1236,346 size=700x383
2026-12-02 11:36:22 UTC  CROP  P08 P08_c02.jpg scan_box=1325,283,1405,347 size=700x560
2026-12-02 11:38:04 UTC  APPLY  places=14 changed=12 page_sha256=746197573e60e821d7ca7ad3619976fe990561047f91188eb8d8d79551757a31 answers_sha256=516e7206815b54d21a1887956d60fe3457c8d06e4bbfbfe58bcf33b38a11084b unknown_commands=0
2026-12-02 11:38:05 UTC  DONE  all conditions hold
2026-12-02 12:14:23 UTC  DONE  all conditions hold
```
