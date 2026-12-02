# How the run worked: Q11_29_11_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_29_11_005

Page: cote 11, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 13:16:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PLAIN | 1 |
| SENSE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:39:34 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=10
2026-12-02 12:40:22 UTC  CROP  P01 P01_c01.jpg scan_box=571,412,1245,535 size=700x128 on=page.jpg
2026-12-02 12:40:23 UTC  CROP  P02 P02_c01.jpg scan_box=136,771,426,941 size=700x410
2026-12-02 12:40:24 UTC  CROP  P02 P02_c02.jpg scan_box=246,655,591,730 size=700x152
2026-12-02 12:40:24 UTC  CROP  P03 P03_c01.jpg scan_box=1004,1033,1424,1111 size=700x130
2026-12-02 12:40:25 UTC  CROP  P03 P03_c02.jpg scan_box=1072,1223,1438,1367 size=700x275
2026-12-02 12:40:26 UTC  CROP  P04 P04_c01.jpg scan_box=716,1145,1052,1221 size=700x158
2026-12-02 12:40:27 UTC  CROP  P05 P05_c01.jpg scan_box=592,1352,854,1497 size=700x387
2026-12-02 12:40:28 UTC  CROP  P05 P05_c02.jpg scan_box=897,1456,1208,1636 size=700x405
2026-12-02 12:40:28 UTC  CROP  P07 P07_c01.jpg scan_box=22,1398,625,1746 size=700x404
2026-12-02 12:40:29 UTC  CROP  P08 P08_c01.jpg scan_box=776,1758,1286,2018 size=700x357
2026-12-02 12:40:29 UTC  CROP  P09 P09_c01.jpg scan_box=831,2025,1393,2136 size=700x138 on=G05
2026-12-02 12:40:29 UTC  CROP  P10 P10_c01.jpg scan_box=672,2126,1307,2211 size=700x94
2026-12-02 12:41:37 UTC  READINGS  places=9 letters=18 seen_sha256=c702d20653d24283c3b5eaa24bf5579eb21f1c1b15b700212da14bda320daacf
2026-12-02 12:43:17 UTC  CROP  X01 X01_c01.jpg scan_box=480,153,1032,260 size=700x136 on=page.jpg
2026-12-02 12:43:17 UTC  CROP  X02 X02_c01.jpg scan_box=546,1883,784,2016 size=700x391 on=G04
2026-12-02 12:44:50 UTC  APPLY  places=9 changed=8 page_sha256=6e388176b5fe29933a38cd9da94fc8edb498ac46ecfea909e25ec056f9b10246 answers_sha256=8cd184a1dfc4bf489aa3cec701e831b7ea6093750930ae644a1eefb394e3b411 unknown_commands=0
2026-12-02 12:44:50 UTC  DONE  all conditions hold
2026-12-02 13:16:26 UTC  DONE  all conditions hold
```
