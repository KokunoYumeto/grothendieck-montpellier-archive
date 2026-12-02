# How the run worked: Q93_22_93_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_22_93_048

Page: cote 93, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 13:42:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:03:46 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=16
2026-12-02 13:05:02 UTC  CROP  P01 P01_c01.jpg scan_box=329,95,529,141 size=700x161
2026-12-02 13:05:02 UTC  CROP  P02 P02_c01.jpg scan_box=200,137,468,208 size=700x185 on=page.jpg
2026-12-02 13:05:03 UTC  CROP  P04 P04_c01.jpg scan_box=1333,235,1545,301 size=700x218
2026-12-02 13:05:03 UTC  CROP  P05 P05_c01.jpg scan_box=1595,315,1693,367 size=700x371
2026-12-02 13:05:04 UTC  CROP  P06 P06_c01.jpg scan_box=603,437,692,501 size=700x503
2026-12-02 13:05:04 UTC  CROP  P06 P06_c02.jpg scan_box=860,438,1190,534 size=700x204
2026-12-02 13:05:04 UTC  CROP  P12 P12_c01.jpg scan_box=1326,879,1453,928 size=700x270
2026-12-02 13:05:05 UTC  CROP  P14 P14_c01.jpg scan_box=1528,1093,1658,1142 size=700x264
2026-12-02 13:05:05 UTC  CROP  P16 P16_c01.jpg scan_box=1463,1583,1626,1640 size=700x245
2026-12-02 13:06:01 UTC  READINGS  places=8 letters=16 seen_sha256=4ab369d07850e0cf6aabe4d83413218965d45ca358bf5cac225bc2e342155f96
2026-12-02 13:06:45 UTC  CROP  X01 X01_c01.jpg scan_box=946,588,1441,643 size=700x78 on=G02
2026-12-02 13:06:46 UTC  CROP  X02 X02_c01.jpg scan_box=886,1154,1261,1216 size=700x116 on=G03
2026-12-02 13:07:34 UTC  APPLY  places=8 changed=5 page_sha256=6d14a274abdc13cb2c1dd04e8d8d6ab8f0a3942dd7fd837d529b2b2a7e922549 answers_sha256=1e4de8b72295036d91ffe5739a1ec40497d29aa01fa1aef0635f46081bed5d22 unknown_commands=0
2026-12-02 13:07:34 UTC  DONE  all conditions hold
2026-12-02 13:34:16 UTC  APPLY  places=8 changed=5 page_sha256=6d14a274abdc13cb2c1dd04e8d8d6ab8f0a3942dd7fd837d529b2b2a7e922549 answers_sha256=c7926ab956cf73ed9c76fe15b75cb0eb99634ccc888fb18ffe38d2cc3e6f9cfd unknown_commands=0
2026-12-02 13:34:16 UTC  DONE  all conditions hold
2026-12-02 13:42:24 UTC  DONE  all conditions hold
```
