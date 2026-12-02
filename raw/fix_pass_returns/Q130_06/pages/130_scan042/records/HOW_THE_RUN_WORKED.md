# How the run worked: Q130_06_130_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_06_130_042

Page: cote 130, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 13:44:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:04:56 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=11
2026-12-02 13:05:56 UTC  CROP  P05 P05_c01.jpg scan_box=554,559,700,679 size=700x575
2026-12-02 13:05:56 UTC  CROP  P05 P05_c02.jpg scan_box=707,478,886,641 size=700x637
2026-12-02 13:05:56 UTC  CROP  P06 P06_c01.jpg scan_box=561,819,732,942 size=700x504
2026-12-02 13:05:57 UTC  CROP  P06 P06_c02.jpg scan_box=741,773,1081,947 size=700x358
2026-12-02 13:05:57 UTC  CROP  P08 P08_c01.jpg scan_box=604,969,706,1036 size=700x460
2026-12-02 13:05:57 UTC  CROP  P09 P09_c01.jpg scan_box=651,1217,767,1285 size=700x410
2026-12-02 13:05:58 UTC  CROP  P10 P10_c01.jpg scan_box=1359,1514,1620,1611 size=700x260
2026-12-02 13:05:58 UTC  CROP  P11 P11_c01.jpg scan_box=822,1850,1168,1981 size=700x265
2026-12-02 13:05:58 UTC  CROP  P11 P11_c02.jpg scan_box=861,1982,1391,2082 size=700x132
2026-12-02 13:07:25 UTC  CROP  P03 P03_c01.jpg scan_box=827,169,1185,265 size=700x188
2026-12-02 13:07:25 UTC  CROP  P10 P10_c02.jpg scan_box=279,1651,738,1718 size=700x102
2026-12-02 13:08:18 UTC  READINGS  places=8 letters=16 seen_sha256=76cbde72c2e9090b988da3297ff3262002c3d3a9e3b3d2f1ac6f8d5980ab7854
2026-12-02 13:09:41 UTC  CROP  P11 P11_c03.jpg scan_box=1130,1994,1257,2076 size=700x452
2026-12-02 13:10:48 UTC  APPLY  places=8 changed=3 page_sha256=6d2b050d35d90d06cdb7cbc70fbe6fc65aeb10928449da5171802c8e275b20f7 answers_sha256=fae917bf5ab8051209bc8659d0d68535828834472dbfe1e52f322945657c4a4f unknown_commands=0
2026-12-02 13:10:48 UTC  DONE  all conditions hold
2026-12-02 13:44:02 UTC  DONE  all conditions hold
```
