# How the run worked: Q85_08_85_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_08_85_041

Page: cote 85, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:35 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=19
2026-12-02 11:42:47 UTC  CROP  P02 P02_c01.jpg scan_box=710,215,816,311 size=700x634
2026-12-02 11:42:47 UTC  CROP  P03 P03_c01.jpg scan_box=908,444,1016,533 size=700x577
2026-12-02 11:42:47 UTC  CROP  P04 P04_c01.jpg scan_box=366,528,588,608 size=700x252
2026-12-02 11:42:48 UTC  CROP  P05 P05_c01.jpg scan_box=518,604,791,672 size=700x174
2026-12-02 11:42:48 UTC  CROP  P07 P07_c01.jpg scan_box=248,669,451,794 size=700x431
2026-12-02 11:42:48 UTC  CROP  P08 P08_c01.jpg scan_box=1197,646,1657,729 size=700x126
2026-12-02 11:42:48 UTC  CROP  P12 P12_c01.jpg scan_box=243,800,910,984 size=700x193
2026-12-02 11:42:48 UTC  CROP  P15 P15_c01.jpg scan_box=1455,1599,1566,1670 size=700x448
2026-12-02 11:42:48 UTC  CROP  P18 P18_c01.jpg scan_box=826,2060,1297,2156 size=700x143
2026-12-02 11:42:49 UTC  CROP  P20 P20_c01.jpg scan_box=13,147,223,461 size=468x700
2026-12-02 11:44:07 UTC  READINGS  places=11 letters=22 seen_sha256=4dc8ab5f62949e8279432ae5e523a95ff953c24dc05b35c94da56a0b6ed24107
2026-12-02 11:46:04 UTC  CROP  P03 P03_c02.jpg scan_box=766,458,930,518 size=700x256
2026-12-02 11:46:04 UTC  CROP  X01 X01_c01.jpg scan_box=489,71,622,133 size=700x326 on=G01
2026-12-02 11:46:39 UTC  CROP  P21 P21_c01.jpg scan_box=9,653,248,769 size=700x340 on=G02
2026-12-02 11:48:46 UTC  APPLY  places=11 changed=4 page_sha256=33886f24bfdb48842915c68cc3e06bb1a5abe1c63bafd7ed2e77a9f96c1ec3b2 answers_sha256=aa69bc53d9e5772b6dfd8824615b1d1e991b8214916f968401c59bae6b1def08 unknown_commands=0
2026-12-02 11:48:46 UTC  DONE  all conditions hold
2026-12-02 12:18:07 UTC  DONE  all conditions hold
```
