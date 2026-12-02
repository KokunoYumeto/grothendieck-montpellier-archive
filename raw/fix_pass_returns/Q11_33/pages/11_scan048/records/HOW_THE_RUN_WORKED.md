# How the run worked: Q11_33_11_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_33_11_048

Page: cote 11, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 12:56:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:37:37 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=12
2026-12-02 12:37:54 UTC  CROP  P01 P01_c01.jpg scan_box=548,167,669,248 size=700x469
2026-12-02 12:37:55 UTC  CROP  P02 P02_c01.jpg scan_box=564,326,646,430 size=552x700
2026-12-02 12:37:55 UTC  CROP  P02 P02_c02.jpg scan_box=1406,298,1647,403 size=700x305
2026-12-02 12:37:55 UTC  CROP  P04 P04_c01.jpg scan_box=1290,451,1507,525 size=700x239
2026-12-02 12:37:55 UTC  CROP  P05 P05_c01.jpg scan_box=587,554,677,642 size=700x684
2026-12-02 12:37:56 UTC  CROP  P05 P05_c02.jpg scan_box=835,563,943,622 size=700x382
2026-12-02 12:37:56 UTC  CROP  P07 P07_c01.jpg scan_box=508,787,655,846 size=700x281
2026-12-02 12:37:56 UTC  CROP  P08 P08_c01.jpg scan_box=1106,761,1189,817 size=700x472
2026-12-02 12:37:56 UTC  CROP  P09 P09_c01.jpg scan_box=200,876,415,960 size=700x273
2026-12-02 12:37:56 UTC  CROP  P09 P09_c02.jpg scan_box=674,1078,986,1191 size=700x254
2026-12-02 12:37:57 UTC  CROP  P10 P10_c01.jpg scan_box=752,1318,922,1402 size=700x346
2026-12-02 12:37:57 UTC  CROP  P11 P11_c01.jpg scan_box=573,1459,630,1504 size=700x553
2026-12-02 12:37:57 UTC  CROP  P12 P12_c01.jpg scan_box=1294,1393,1367,1482 size=574x700
2026-12-02 12:40:03 UTC  CROP  X01 X01_c01.jpg scan_box=206,949,280,1011 size=700x586 on=G02
2026-12-02 12:40:05 UTC  READINGS  places=10 letters=16 seen_sha256=4d92e14e3fe97c3660b800a5fd019f49fe4203137275895684b067ce837ff2fb
2026-12-02 12:41:32 UTC  APPLY  places=10 changed=9 page_sha256=3639beb07dd6a7fe26b4a678eca1fb1d019ba1b7dc9bfab36837485ed015ef37 answers_sha256=bf83f96ad9aef20f8a2efb780fc8000e9aa0a3cbff9f137cc8b2d8b37f1c319f unknown_commands=0
2026-12-02 12:41:32 UTC  DONE  all conditions hold
2026-12-02 12:45:45 UTC  APPLY  places=10 changed=9 page_sha256=8f082d6543e679b3985cf4ad1fb30b2ae9248b97973cfbedba8f6ffe474a300c answers_sha256=bf83f96ad9aef20f8a2efb780fc8000e9aa0a3cbff9f137cc8b2d8b37f1c319f unknown_commands=0
2026-12-02 12:45:45 UTC  DONE  all conditions hold
2026-12-02 12:53:03 UTC  APPLY  places=10 changed=9 page_sha256=8f082d6543e679b3985cf4ad1fb30b2ae9248b97973cfbedba8f6ffe474a300c answers_sha256=857af26cbe61a649edbe69ca0bee5255b52440856df29422138f5d632dcc33da unknown_commands=0
2026-12-02 12:53:03 UTC  DONE  all conditions hold
2026-12-02 12:56:00 UTC  DONE  all conditions hold
```
