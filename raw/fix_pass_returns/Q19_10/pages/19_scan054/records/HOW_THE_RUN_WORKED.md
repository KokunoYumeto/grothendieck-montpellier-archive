# How the run worked: Q19_10_19_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_10_19_054

Page: cote 19, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 13:44:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:06:55 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=17
2026-12-02 13:09:00 UTC  CROP  P01 P01_c01.jpg scan_box=1011,71,1299,153 size=700x199
2026-12-02 13:09:00 UTC  CROP  P04 P04_c01.jpg scan_box=415,753,685,818 size=700x169
2026-12-02 13:09:00 UTC  CROP  P05 P05_c01.jpg scan_box=1403,743,1547,797 size=700x262
2026-12-02 13:09:00 UTC  CROP  P08 P08_c01.jpg scan_box=984,1259,1088,1325 size=700x444
2026-12-02 13:09:01 UTC  CROP  P09 P09_c01.jpg scan_box=665,1352,764,1446 size=700x665
2026-12-02 13:09:01 UTC  CROP  P10 P10_c01.jpg scan_box=435,1466,575,1553 size=700x435
2026-12-02 13:09:01 UTC  CROP  P11 P11_c01.jpg scan_box=1470,1428,1536,1470 size=700x445
2026-12-02 13:09:02 UTC  CROP  P12 P12_c01.jpg scan_box=1044,1507,1225,1588 size=700x313
2026-12-02 13:09:02 UTC  CROP  P13 P13_c01.jpg scan_box=1085,1636,1206,1692 size=700x324
2026-12-02 13:09:02 UTC  CROP  P14 P14_c01.jpg scan_box=1185,1867,1369,1936 size=700x262
2026-12-02 13:09:02 UTC  CROP  P15 P15_c01.jpg scan_box=298,1965,826,2062 size=700x129 on=page.jpg
2026-12-02 13:09:02 UTC  CROP  P18 P18_c01.jpg scan_box=42,1449,406,1564 size=700x221 on=page.jpg
2026-12-02 13:10:29 UTC  READINGS  places=12 letters=23 seen_sha256=47a39ed4160c4be702288fab7a61c6304ce033d060ac1bc2d0d944cf0a6b5d7a
2026-12-02 13:12:15 UTC  CROP  X01 X01_c01.jpg scan_box=987,1962,1400,2085 size=700x208 on=page.jpg
2026-12-02 13:13:32 UTC  APPLY  places=12 changed=5 page_sha256=01c48b562ff46711e43bb72a58783e79be1ca85c669e790a13acc4cf4b916119 answers_sha256=574bb363b0e71e13d06de44661a7b639e234ae65c8ee5686377093202ee8af58 unknown_commands=0
2026-12-02 13:13:32 UTC  DONE  all conditions hold
2026-12-02 13:44:01 UTC  DONE  all conditions hold
```
