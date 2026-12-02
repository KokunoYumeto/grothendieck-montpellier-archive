# How the run worked: Q138_12_138_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_12_138_073

Page: cote 138, scan 73. Written by tools/done.py from out/progress.log, 2026-12-02 13:14:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:01:41 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=11
2026-12-02 13:03:28 UTC  CROP  P01 P01_c01.jpg scan_box=468,58,550,138 size=700x683
2026-12-02 13:03:28 UTC  CROP  P03 P03_c01.jpg scan_box=683,316,759,380 size=700x589
2026-12-02 13:03:29 UTC  CROP  P04 P04_c01.jpg scan_box=647,1030,856,1108 size=700x261
2026-12-02 13:03:30 UTC  CROP  P05 P05_c01.jpg scan_box=777,1239,890,1326 size=700x539
2026-12-02 13:03:30 UTC  CROP  P06 P06_c01.jpg scan_box=1227,1209,1632,1350 size=700x244
2026-12-02 13:03:31 UTC  CROP  P09 P09_c01.jpg scan_box=1429,1632,1530,1722 size=700x624
2026-12-02 13:03:31 UTC  CROP  P10 P10_c01.jpg scan_box=545,1912,679,2018 size=700x554
2026-12-02 13:03:31 UTC  CROP  P11 P11_c01.jpg scan_box=1100,2190,1221,2293 size=700x596
2026-12-02 13:05:22 UTC  READINGS  places=8 letters=16 seen_sha256=d13ce2aa50adc8eed1038aacf3ddedab1860e3323e4bc83bc12803978fafc93e
2026-12-02 13:06:58 UTC  CROP  X01 X01_c01.jpg scan_box=286,1392,473,1506 size=700x427 on=G02
2026-12-02 13:06:59 UTC  CROP  P10 P10_c02.jpg scan_box=422,1964,564,2021 size=700x281
2026-12-02 13:12:48 UTC  APPLY  places=8 changed=3 page_sha256=6405dfbf508848d92c99d2c00fb111e3ca9dcd7d7fc8e62a853f67adfd4e28e9 answers_sha256=990a0f5efef564504a35db35f15b65bce6acc5176793307e2b71fd2a83d2af7b unknown_commands=0
2026-12-02 13:12:48 UTC  DONE  all conditions hold
2026-12-02 13:14:01 UTC  DONE  all conditions hold
```
