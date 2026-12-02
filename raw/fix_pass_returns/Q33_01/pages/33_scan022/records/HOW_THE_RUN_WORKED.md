# How the run worked: Q33_01_33_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_01_33_022

Page: cote 33, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: P17 (none (G04 x0.95)).

## The log

```
2026-12-02 11:43:07 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=24
2026-12-02 11:44:56 UTC  CROP  P01 P01_c01.jpg scan_box=631,66,802,134 size=700x278
2026-12-02 11:44:56 UTC  CROP  P02 P02_c01.jpg scan_box=600,328,790,394 size=700x243
2026-12-02 11:44:56 UTC  CROP  P04 P04_c01.jpg scan_box=380,588,603,657 size=700x217
2026-12-02 11:44:56 UTC  CROP  P05 P05_c01.jpg scan_box=946,586,1071,650 size=700x358
2026-12-02 11:44:57 UTC  CROP  P09 P09_c01.jpg scan_box=1405,660,1642,756 size=700x284
2026-12-02 11:44:57 UTC  CROP  P10 P10_c01.jpg scan_box=236,788,567,869 size=700x171
2026-12-02 11:44:57 UTC  CROP  P11 P11_c01.jpg scan_box=1115,727,1250,800 size=700x379
2026-12-02 11:44:57 UTC  CROP  P12 P12_c01.jpg scan_box=559,814,917,913 size=700x194
2026-12-02 11:44:57 UTC  CROP  P13 P13_c01.jpg scan_box=1098,825,1319,905 size=700x253
2026-12-02 11:44:58 UTC  CROP  P14 P14_c01.jpg scan_box=568,957,675,1057 size=700x654
2026-12-02 11:44:58 UTC  CROP  P18 P18_c01.jpg scan_box=392,1238,701,1339 size=700x229
2026-12-02 11:44:58 UTC  CROP  P18 P18_c02.jpg scan_box=1308,1178,1644,1301 size=700x256
2026-12-02 11:44:58 UTC  CROP  P19 P19_c01.jpg scan_box=460,1481,669,1602 size=700x405
2026-12-02 11:44:58 UTC  CROP  P19 P19_c02.jpg scan_box=833,1494,1317,1593 size=700x143
2026-12-02 11:44:58 UTC  CROP  P22 P22_c01.jpg scan_box=640,1811,1004,1928 size=700x225
2026-12-02 11:44:59 UTC  CROP  P24 P24_c01.jpg scan_box=473,1999,747,2094 size=700x243
2026-12-02 11:44:59 UTC  CROP  X01 X01_c01.jpg scan_box=467,699,602,765 size=700x342 on=G03
2026-12-02 11:44:59 UTC  CROP  X02 X02_c01.jpg scan_box=476,1939,607,2010 size=700x379 on=G05
2026-12-02 11:47:06 UTC  CROP  X03 X03_c01.jpg scan_box=1283,573,1469,640 size=700x252 on=G03
2026-12-02 11:47:07 UTC  READINGS  places=15 letters=29 seen_sha256=da3161dfe6e9b86598a33befac69c42df853ef207d9d9977d921adc9b2ecc976
2026-12-02 11:50:34 UTC  APPLY  places=15 changed=14 page_sha256=64d816c4d2222147a5373f8945ebf5c2ce2b037099b071a26d725a3f8afa7777 answers_sha256=afec91f144aa58f42e33f8af415c9b3fc9ea0f60c2e58a827199da688f531987 unknown_commands=0
2026-12-02 11:50:34 UTC  DONE-NOT-YET  1 missing
2026-12-02 11:50:46 UTC  CROP  X05 X05_c01.jpg scan_box=251,1741,509,1834 size=700x252 on=G05
2026-12-02 11:51:00 UTC  APPLY  places=15 changed=14 page_sha256=64d816c4d2222147a5373f8945ebf5c2ce2b037099b071a26d725a3f8afa7777 answers_sha256=afec91f144aa58f42e33f8af415c9b3fc9ea0f60c2e58a827199da688f531987 unknown_commands=0
2026-12-02 11:51:00 UTC  DONE  all conditions hold
2026-12-02 12:05:38 UTC  DONE  all conditions hold
```
