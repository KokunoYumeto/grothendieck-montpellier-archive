# How the run worked: Q133_04_133_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_04_133_029

Page: cote 133, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:12:04 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=12
2026-12-02 13:12:43 UTC  CROP  P01 P01_c01.jpg scan_box=614,57,966,143 size=700x171
2026-12-02 13:12:43 UTC  CROP  P07 P07_c01.jpg scan_box=884,416,1236,537 size=700x241
2026-12-02 13:12:43 UTC  CROP  P08 P08_c01.jpg scan_box=421,575,805,690 size=700x210
2026-12-02 13:12:43 UTC  CROP  P09 P09_c01.jpg scan_box=729,1014,971,1112 size=700x283
2026-12-02 13:12:43 UTC  CROP  P09 P09_c02.jpg scan_box=1097,1005,1371,1122 size=700x299
2026-12-02 13:12:44 UTC  CROP  P10 P10_c01.jpg scan_box=1121,1098,1328,1213 size=700x389
2026-12-02 13:12:44 UTC  CROP  P12 P12_c01.jpg scan_box=796,1259,935,1338 size=700x398
2026-12-02 13:12:44 UTC  CROP  X01 X01_c01.jpg scan_box=986,1495,1270,1639 size=700x355 on=page.jpg
2026-12-02 13:13:23 UTC  READINGS  places=6 letters=11 seen_sha256=ddcbb5f8f897a464995c302db6d2d69fb40c5dbcfdec5cfc4872bc93fa5f8d00
2026-12-02 13:14:28 UTC  APPLY  places=6 changed=3 page_sha256=2dd471d9aa74f0797eebea1d705ec4d688182d7e2e331a757936250dccf3938e answers_sha256=7f8ed097d9532eb740ed7ad9794079a325d33c4e36add35d5f0a387d93c92bcc unknown_commands=0
2026-12-02 13:14:28 UTC  DONE  all conditions hold
2026-12-02 13:28:56 UTC  DONE  all conditions hold
```
