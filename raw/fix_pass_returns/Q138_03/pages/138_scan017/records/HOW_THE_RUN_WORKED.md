# How the run worked: Q138_03_138_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_03_138_017

Page: cote 138, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 13:35:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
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
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:06:43 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=12
2026-12-02 13:07:27 UTC  CROP  P02 P02_c01.jpg scan_box=772,342,883,413 size=700x448
2026-12-02 13:07:28 UTC  CROP  P03 P03_c01.jpg scan_box=1342,366,1613,441 size=700x194
2026-12-02 13:07:28 UTC  CROP  P07 P07_c01.jpg scan_box=915,548,1009,610 size=700x462
2026-12-02 13:07:28 UTC  CROP  P08 P08_c01.jpg scan_box=1114,724,1474,819 size=700x185
2026-12-02 13:07:28 UTC  CROP  P10 P10_c01.jpg scan_box=490,967,747,1055 size=700x240
2026-12-02 13:07:29 UTC  CROP  P11 P11_c01.jpg scan_box=1388,977,1656,1049 size=700x188
2026-12-02 13:07:29 UTC  CROP  X01 X01_c01.jpg scan_box=1332,388,1426,477 size=700x663 on=G01
2026-12-02 13:08:47 UTC  READINGS  places=6 letters=11 seen_sha256=829f94b72d3076179094f928ab00121d87b8ba1d90281efbae17f50e29767296
2026-12-02 13:10:15 UTC  CROP  X01 X01_c02.jpg scan_box=751,80,1349,160 size=700x94 on=G01
2026-12-02 13:12:01 UTC  APPLY  places=6 changed=3 page_sha256=fa8f439e9d1293adc76b097b43a9ba3063eba169c5883ea3ae37f3d7b408d9fa answers_sha256=1cdaa8c31189505caa1869df747408271080b0e372332d18778d061dd6c7b08a unknown_commands=0
2026-12-02 13:12:01 UTC  DONE  all conditions hold
2026-12-02 13:32:36 UTC  DONE  all conditions hold
2026-12-02 13:35:49 UTC  DONE  all conditions hold
```
