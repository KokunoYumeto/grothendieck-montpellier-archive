# How the run worked: Q31_10_31_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_10_31_035

Page: cote 31, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 13:35:00 UTC.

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
| a letter | 1 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:10:05 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=21
2026-12-02 13:10:51 UTC  CROP  P01 P01_c01.jpg scan_box=19,26,141,148 size=700x700 on=page.jpg
2026-12-02 13:10:52 UTC  CROP  P02 P02_c01.jpg scan_box=836,312,943,371 size=700x386
2026-12-02 13:10:52 UTC  CROP  P03 P03_c01.jpg scan_box=309,458,437,560 size=700x558
2026-12-02 13:10:52 UTC  CROP  P05 P05_c01.jpg scan_box=406,536,531,610 size=700x414
2026-12-02 13:10:52 UTC  CROP  P09 P09_c01.jpg scan_box=892,838,1148,923 size=700x232
2026-12-02 13:10:52 UTC  CROP  P10 P10_c01.jpg scan_box=1279,823,1658,923 size=700x185
2026-12-02 13:10:52 UTC  CROP  P12 P12_c01.jpg scan_box=657,1016,1219,1117 size=700x126
2026-12-02 13:10:53 UTC  CROP  P12 P12_c02.jpg scan_box=1216,976,1658,1078 size=700x162
2026-12-02 13:10:53 UTC  CROP  P18 P18_c01.jpg scan_box=884,1178,1048,1305 size=700x542
2026-12-02 13:11:57 UTC  READINGS  places=8 letters=15 seen_sha256=3b4c7e2e920535036fb59b567b8191eab26428cd2a80c6fd2f03d463af2691e6
2026-12-02 13:12:30 UTC  CROP  P01 P01_c02.jpg scan_box=676,49,764,152 size=598x700 on=page.jpg
2026-12-02 13:12:30 UTC  CROP  P12 P12_c03.jpg scan_box=657,1040,773,1112 size=700x434
2026-12-02 13:13:42 UTC  APPLY  places=8 changed=2 page_sha256=7e7a592a711e75105bca7942b04efbfaa9845b2eb36fda3209d0090dd3d9c216 answers_sha256=25742e92cee07c5aa8cc7fe28408712520c1e968369bc8163df6ac64a9a3e063 unknown_commands=0
2026-12-02 13:13:42 UTC  DONE  all conditions hold
2026-12-02 13:33:32 UTC  APPLY  places=8 changed=2 page_sha256=7e7a592a711e75105bca7942b04efbfaa9845b2eb36fda3209d0090dd3d9c216 answers_sha256=49f7a6b3792609561806633d5e336d368edaf61806904dd2ae32332062cffe2c unknown_commands=0
2026-12-02 13:33:32 UTC  DONE  all conditions hold
2026-12-02 13:34:32 UTC  DONE  all conditions hold
2026-12-02 13:35:00 UTC  DONE  all conditions hold
```
