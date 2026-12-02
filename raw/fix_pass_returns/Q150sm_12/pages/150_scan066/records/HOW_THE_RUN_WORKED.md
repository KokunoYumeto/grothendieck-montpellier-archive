# How the run worked: Q150sm_12_150_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q150sm_12_150_066

Page: cote 150, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 15:43:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:38:49 UTC  PLACES  places=11 pictures=5 his=1 placed_by_map=29
2026-12-02 15:39:47 UTC  CROP  P01 P01_c01.jpg scan_box=414,51,477,105 size=700x600
2026-12-02 15:39:47 UTC  CROP  P02 P02_c01.jpg scan_box=652,45,1048,149 size=700x184
2026-12-02 15:39:48 UTC  CROP  P04 P04_c01.jpg scan_box=646,159,731,223 size=700x527
2026-12-02 15:39:48 UTC  CROP  P06 P06_c01.jpg scan_box=340,244,726,373 size=700x234
2026-12-02 15:39:49 UTC  CROP  P12 P12_c01.jpg scan_box=472,916,767,1025 size=700x259
2026-12-02 15:39:49 UTC  CROP  P13 P13_c01.jpg scan_box=991,959,1088,1012 size=700x382
2026-12-02 15:39:50 UTC  CROP  P14 P14_c01.jpg scan_box=860,1005,1288,1078 size=700x119
2026-12-02 15:39:50 UTC  CROP  P20 P20_c01.jpg scan_box=860,1866,1146,1978 size=700x274
2026-12-02 15:39:50 UTC  CROP  P21 P21_c01.jpg scan_box=1005,2001,1142,2049 size=700x245
2026-12-02 15:39:51 UTC  CROP  P26 P26_c01.jpg scan_box=1177,2058,1330,2149 size=700x416
2026-12-02 15:39:51 UTC  CROP  X01 X01_c01.jpg scan_box=902,1565,1057,1625 size=700x271 on=G03
2026-12-02 15:39:52 UTC  CROP  X02 X02_c01.jpg scan_box=1005,2236,1286,2300 size=700x159 on=G05
2026-12-02 15:40:36 UTC  READINGS  places=11 letters=15 seen_sha256=3cc7942f157ea231efd3116b908268094bfe1e68b801f81fa8bb524b5ecb5095
2026-12-02 15:41:38 UTC  CROP  P12 P12_c02.jpg scan_box=506,957,581,1020 size=700x588
2026-12-02 15:43:03 UTC  APPLY  places=11 changed=8 page_sha256=8b0b5579e44eec49018e29def0d64dfc498e0d2c0774c42062adf89ea5ce1790 answers_sha256=514814fe215cb52c500e6e4696355930fd182120a18ec3b5aa5e65ab53aba943 unknown_commands=0
2026-12-02 15:43:03 UTC  DONE  all conditions hold
```
