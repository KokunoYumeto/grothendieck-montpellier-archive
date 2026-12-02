# How the run worked: Q148s_02_148_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_02_148_031

Page: cote 148, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 16:40:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:05:00 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=7
2026-12-02 16:23:19 UTC  CROP  P01 P01_c01.jpg scan_box=1052,610,1817,805 size=700x178
2026-12-02 16:23:20 UTC  CROP  P03 P03_c01.jpg scan_box=116,2110,371,2187 size=700x211
2026-12-02 16:23:20 UTC  CROP  P07 P07_c01.jpg scan_box=1063,2100,1301,2183 size=700x244
2026-12-02 16:23:21 UTC  CROP  P01 P01_c02.jpg scan_box=408,1280,1593,1381 size=700x60
2026-12-02 16:23:21 UTC  CROP  X01 X01_c01.jpg scan_box=286,2012,568,2078 size=700x164 on=G02
2026-12-02 16:24:21 UTC  CROP  P01 P01_c03.jpg scan_box=1373,1291,1550,1370 size=700x312
2026-12-02 16:24:53 UTC  READINGS  places=4 letters=5 seen_sha256=45ed0a8a40d0697fac5781c606a611a537ba55cfdfb36d7a88a4668740a96f88
2026-12-02 16:25:51 UTC  CROP  P02 P02_c01.jpg scan_box=406,1896,571,2079 size=631x700 on=G02
2026-12-02 16:27:23 UTC  APPLY  places=4 changed=2 page_sha256=a44b7481b378436d253b4d4568abcd6f01f89f0f45ff3c611ce675f99854642d answers_sha256=2f05e99e48a007ab4b26b8c34be274e2f5b930177976a160b08151d12087d6fd unknown_commands=0
2026-12-02 16:27:24 UTC  DONE  all conditions hold
2026-12-02 16:40:13 UTC  DONE  all conditions hold
```
