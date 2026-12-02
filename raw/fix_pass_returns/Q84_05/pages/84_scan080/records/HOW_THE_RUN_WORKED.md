# How the run worked: Q84_05_84_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_05_84_080

Page: cote 84, scan 80. Written by tools/done.py from out/progress.log, 2026-12-02 13:19:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:59:59 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=10
2026-12-02 13:01:37 UTC  CROP  P01 P01_c01.jpg scan_box=332,14,925,83 size=700x81
2026-12-02 13:01:38 UTC  CROP  P04 P04_c01.jpg scan_box=638,211,778,303 size=700x460
2026-12-02 13:01:38 UTC  CROP  P06 P06_c01.jpg scan_box=200,329,363,414 size=700x365
2026-12-02 13:01:38 UTC  CROP  P08 P08_c01.jpg scan_box=526,534,973,737 size=700x318
2026-12-02 13:01:38 UTC  CROP  P08 P08_c02.jpg scan_box=964,569,1367,676 size=700x186
2026-12-02 13:01:39 UTC  CROP  P09 P09_c01.jpg scan_box=847,1030,948,1140 size=643x700
2026-12-02 13:01:39 UTC  CROP  P10 P10_c01.jpg scan_box=640,1210,1109,1475 size=700x396
2026-12-02 13:01:39 UTC  CROP  P11 P11_c01.jpg scan_box=0,1236,558,1847 size=639x700 on=page.jpg
2026-12-02 13:01:39 UTC  CROP  P11 P11_c02.jpg scan_box=394,1148,965,1751 size=663x700 on=page.jpg
2026-12-02 13:01:39 UTC  CROP  P11 P11_c03.jpg scan_box=0,1730,558,2333 size=648x700 on=page.jpg
2026-12-02 13:01:40 UTC  CROP  P11 P11_c04.jpg scan_box=390,1671,965,2301 size=639x700 on=page.jpg
2026-12-02 13:02:43 UTC  CROP  P02 P02_c01.jpg scan_box=238,61,314,137 size=700x700
2026-12-02 13:02:43 UTC  CROP  P05 P05_c01.jpg scan_box=815,222,1110,322 size=700x237
2026-12-02 13:05:53 UTC  READINGS  places=10 letters=19 seen_sha256=ce9b89d1fad7824a5a1a54dc56cc8c4cd1feeff20fcdf571da5da3086faa59a9
2026-12-02 13:10:42 UTC  APPLY  places=10 changed=5 page_sha256=5aab0d6cbf4484ccaaaef145e60de1e4919273c4cec5cae415af3bb1c9ae87a1 answers_sha256=b70c04014f846c145b9abd088cfe77111d2e5ebe07e6a4c5f09a777d858eb671 unknown_commands=0
2026-12-02 13:10:43 UTC  DONE  all conditions hold
2026-12-02 13:19:56 UTC  DONE  all conditions hold
```
