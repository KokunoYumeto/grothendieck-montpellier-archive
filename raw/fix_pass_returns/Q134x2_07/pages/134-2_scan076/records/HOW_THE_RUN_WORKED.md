# How the run worked: Q134x2_07_134-2_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_07_134-2_076

Page: cote 134-2, scan 76. Written by tools/done.py from out/progress.log, 2026-12-02 19:32:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:28:06 UTC  PLACES  places=6 pictures=8 his=0 placed_by_map=19
2026-12-02 19:28:45 UTC  CROP  P01 P01_c01.jpg scan_box=772,95,920,195 size=700x473 on=page.jpg
2026-12-02 19:28:46 UTC  CROP  P04 P04_c01.jpg scan_box=1186,679,1478,770 size=700x218
2026-12-02 19:28:46 UTC  CROP  P05 P05_c01.jpg scan_box=1429,782,1649,836 size=700x172
2026-12-02 19:28:46 UTC  CROP  P10 P10_c01.jpg scan_box=937,1279,1075,1325 size=700x233
2026-12-02 19:28:47 UTC  CROP  P12 P12_c01.jpg scan_box=1487,1341,1572,1388 size=700x387
2026-12-02 19:28:48 UTC  CROP  P14 P14_c01.jpg scan_box=718,1864,844,1924 size=700x333
2026-12-02 19:30:04 UTC  READINGS  places=6 letters=12 seen_sha256=3114a3193d03c3cabf7d18500b118c27a45404a5e183b613254ff208c3867d51
2026-12-02 19:32:20 UTC  APPLY  places=6 changed=4 page_sha256=e7ae02899b6d8b15bedd7ce178257f1129f8049126c0da8c0f00c90f5deb0ba6 answers_sha256=9abd94c494ab86604aa629825c807343748a86b147f333b2affba92c024af486 unknown_commands=0
2026-12-02 19:32:20 UTC  DONE  all conditions hold
```
