# How the run worked: Q93_15_93_220

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_15_93_220

Page: cote 93, scan 220. Written by tools/done.py from out/progress.log, 2026-12-02 19:43:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:38:45 UTC  PLACES  places=8 pictures=2 his=0 placed_by_map=8
2026-12-02 19:39:19 UTC  CROP  P01 P01_c01.jpg scan_box=258,41,620,148 size=700x207
2026-12-02 19:39:20 UTC  CROP  P01 P01_c02.jpg scan_box=629,38,989,146 size=700x210
2026-12-02 19:39:21 UTC  CROP  P02 P02_c01.jpg scan_box=143,202,599,279 size=700x118
2026-12-02 19:39:21 UTC  CROP  P03 P03_c01.jpg scan_box=97,280,231,358 size=700x407
2026-12-02 19:39:22 UTC  CROP  P04 P04_c01.jpg scan_box=1176,246,1400,331 size=700x266
2026-12-02 19:39:23 UTC  CROP  P05 P05_c01.jpg scan_box=1301,357,1481,445 size=700x342
2026-12-02 19:39:23 UTC  CROP  P06 P06_c01.jpg scan_box=1084,591,1511,673 size=700x134
2026-12-02 19:39:23 UTC  CROP  P07 P07_c01.jpg scan_box=786,684,999,749 size=700x214
2026-12-02 19:39:24 UTC  CROP  P08 P08_c01.jpg scan_box=280,762,812,848 size=700x113
2026-12-02 19:40:34 UTC  READINGS  places=8 letters=16 seen_sha256=24e03de0b77a63a384c4d71c3c3ad1b630a1ba05ed4b4bdb4a5f855167e00b1b
2026-12-02 19:41:55 UTC  CROP  P01 P01_c03.jpg scan_box=259,45,364,127 size=700x547
2026-12-02 19:43:06 UTC  APPLY  places=8 changed=5 page_sha256=6d1e71b539e44091b5d0a7986f58d87ce2ce936af6a5719536ff6b156297f907 answers_sha256=21aa0e246e69abada81762a88ff085a343d5c910b36584ffca95879d6a9cdea7 unknown_commands=0
2026-12-02 19:43:07 UTC  DONE  all conditions hold
```
