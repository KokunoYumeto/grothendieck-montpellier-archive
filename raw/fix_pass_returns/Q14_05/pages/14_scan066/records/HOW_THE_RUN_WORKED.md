# How the run worked: Q14_05_14_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_05_14_066

Page: cote 14, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 12:56:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:21:17 UTC  PLACES  places=9 pictures=7 his=0 placed_by_map=11
2026-12-02 12:22:40 UTC  CROP  P01 P01_c01.jpg scan_box=1318,69,1498,139 size=700x272
2026-12-02 12:22:40 UTC  CROP  P02 P02_c01.jpg scan_box=1241,126,1651,237 size=700x190
2026-12-02 12:22:40 UTC  CROP  P05 P05_c01.jpg scan_box=1169,438,1611,603 size=700x261
2026-12-02 12:22:41 UTC  CROP  P06 P06_c01.jpg scan_box=1314,586,1640,723 size=700x294
2026-12-02 12:22:41 UTC  CROP  P06 P06_c02.jpg scan_box=1099,631,1358,751 size=700x324
2026-12-02 12:22:41 UTC  CROP  P06 P06_c03.jpg scan_box=372,644,774,758 size=700x199
2026-12-02 12:22:41 UTC  CROP  P07 P07_c01.jpg scan_box=398,773,610,866 size=700x307
2026-12-02 12:22:42 UTC  CROP  P08 P08_c01.jpg scan_box=616,1124,902,1201 size=700x188
2026-12-02 12:22:42 UTC  CROP  P08 P08_c02.jpg scan_box=823,1433,1089,1534 size=700x266
2026-12-02 12:22:42 UTC  CROP  P09 P09_c01.jpg scan_box=275,1949,517,2041 size=700x266
2026-12-02 12:22:42 UTC  CROP  P10 P10_c01.jpg scan_box=282,2046,470,2119 size=700x272
2026-12-02 12:22:42 UTC  CROP  P11 P11_c01.jpg scan_box=895,2029,1281,2115 size=700x156
2026-12-02 12:24:37 UTC  READINGS  places=9 letters=18 seen_sha256=59b4a940667f49ad04abd49c9e59cad817a0b7b300ac657ce7a8cc1260b07e27
2026-12-02 12:25:39 UTC  CROP  P08 P08_c03.jpg scan_box=222,1139,533,1239 size=700x225
2026-12-02 12:27:47 UTC  APPLY  places=9 changed=4 page_sha256=879713a08d6be5d8c23749bff67723783ef9093cce242ffce0ffbbf66c503290 answers_sha256=0d8aa5a6f689dba36cd728853f4bbbe461e20d1be4f2e361b99da0192f3401f9 unknown_commands=0
2026-12-02 12:27:47 UTC  DONE  all conditions hold
2026-12-02 12:56:03 UTC  DONE  all conditions hold
```
