# How the run worked: Q8_88_8_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q8_88_8_044

Page: cote 8, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 11:57:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:25:15 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=24
2026-12-02 11:26:35 UTC  CROP  P01 P01_c01.jpg scan_box=614,168,706,279 size=580x700
2026-12-02 11:26:35 UTC  CROP  P01 P01_c02.jpg scan_box=767,165,1034,268 size=700x270
2026-12-02 11:26:35 UTC  CROP  P02 P02_c01.jpg scan_box=574,353,744,441 size=700x362
2026-12-02 11:26:35 UTC  CROP  P03 P03_c01.jpg scan_box=683,377,815,458 size=700x430
2026-12-02 11:26:35 UTC  CROP  P05 P05_c01.jpg scan_box=970,545,1204,621 size=700x227
2026-12-02 11:26:35 UTC  CROP  P07 P07_c01.jpg scan_box=989,614,1331,678 size=700x131
2026-12-02 11:26:36 UTC  CROP  P08 P08_c01.jpg scan_box=1019,711,1188,770 size=700x244
2026-12-02 11:26:36 UTC  CROP  P09 P09_c01.jpg scan_box=1167,664,1253,737 size=700x594
2026-12-02 11:26:36 UTC  CROP  P10 P10_c01.jpg scan_box=1275,693,1394,778 size=700x500
2026-12-02 11:26:36 UTC  CROP  P11 P11_c01.jpg scan_box=1392,683,1577,773 size=700x341
2026-12-02 11:26:36 UTC  CROP  P12 P12_c01.jpg scan_box=841,743,1252,821 size=700x133
2026-12-02 11:26:37 UTC  CROP  P12 P12_c02.jpg scan_box=1244,761,1665,867 size=700x176
2026-12-02 11:26:37 UTC  CROP  P12 P12_c03.jpg scan_box=763,800,1409,879 size=700x86
2026-12-02 11:26:37 UTC  CROP  P14 P14_c01.jpg scan_box=487,1101,889,1188 size=700x151
2026-12-02 11:26:37 UTC  CROP  P18 P18_c01.jpg scan_box=759,1508,1057,1584 size=700x179
2026-12-02 11:26:37 UTC  CROP  P20 P20_c01.jpg scan_box=1088,1657,1329,1732 size=700x218
2026-12-02 11:26:37 UTC  CROP  P23 P23_c01.jpg scan_box=183,2044,390,2124 size=700x271
2026-12-02 11:27:56 UTC  READINGS  places=15 letters=30 seen_sha256=4c7e350bf701c55270ef5b2850e6c6d4976c58847e354aac844062fd89dd9dd6
2026-12-02 11:28:51 UTC  CROP  P07 P07_c02.jpg scan_box=1336,597,1631,668 size=700x168
2026-12-02 11:30:51 UTC  APPLY  places=15 changed=4 page_sha256=70e15496a2bd2ce9f670ac3650b4e8ab593614506bc796dd53ee73a4e9f8bbfd answers_sha256=5a4f4055d24711b4a4cc590989b3e39b101d71d04c62c0e690b3c321e0a64ca6 unknown_commands=0
2026-12-02 11:30:51 UTC  DONE  all conditions hold
2026-12-02 11:55:58 UTC  APPLY  places=15 changed=4 page_sha256=70e15496a2bd2ce9f670ac3650b4e8ab593614506bc796dd53ee73a4e9f8bbfd answers_sha256=b78a0eabbb7552433d523d2b1a0835bd61e923ff464cc4b3dcf8f5c0f6288e47 unknown_commands=0
2026-12-02 11:55:58 UTC  DONE  all conditions hold
2026-12-02 11:57:36 UTC  DONE  all conditions hold
```
