# How the run worked: Q12s_08_12_112

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_08_12_112

Page: cote 12, scan 112. Written by tools/done.py from out/progress.log, 2026-12-02 15:41:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 8 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:36:56 UTC  PLACES  places=12 pictures=7 his=0 placed_by_map=34
2026-12-02 15:38:00 UTC  CROP  P01 P01_c01.jpg scan_box=573,17,971,58 size=700x72
2026-12-02 15:38:00 UTC  CROP  P02 P02_c01.jpg scan_box=434,55,499,112 size=700x614
2026-12-02 15:38:01 UTC  CROP  P09 P09_c01.jpg scan_box=1119,445,1238,513 size=700x400
2026-12-02 15:38:01 UTC  CROP  P11 P11_c01.jpg scan_box=288,714,485,781 size=700x238
2026-12-02 15:38:01 UTC  CROP  P14 P14_c01.jpg scan_box=292,949,471,1015 size=700x258
2026-12-02 15:38:01 UTC  CROP  P17 P17_c01.jpg scan_box=497,1001,584,1061 size=700x483
2026-12-02 15:38:01 UTC  CROP  P21 P21_c01.jpg scan_box=1336,1284,1413,1332 size=700x436
2026-12-02 15:38:02 UTC  CROP  P27 P27_c01.jpg scan_box=972,1527,1137,1613 size=700x365
2026-12-02 15:38:02 UTC  CROP  P31 P31_c01.jpg scan_box=488,1779,649,1844 size=700x283
2026-12-02 15:38:02 UTC  CROP  P32 P32_c01.jpg scan_box=836,1889,1611,1975 size=700x78
2026-12-02 15:38:02 UTC  CROP  P33 P33_c01.jpg scan_box=358,2023,661,2096 size=700x169
2026-12-02 15:38:02 UTC  CROP  P37 P37_c01.jpg scan_box=19,1439,273,1680 size=700x664
2026-12-02 15:38:02 UTC  CROP  X01 X01_c01.jpg scan_box=810,521,1316,600 size=700x109 on=G02
2026-12-02 15:38:58 UTC  READINGS  places=12 letters=12 seen_sha256=cb3d7d4205116fe91671119c95f28dc9b8694df03f3d76f3f5199691a63ef8a1
2026-12-02 15:41:12 UTC  APPLY-STOPPED  row P37: confidence is ''; write high, medium or low.
2026-12-02 15:41:32 UTC  APPLY  places=12 changed=4 page_sha256=ccc0d138dcec4093f6ce8d32493b018e62fae500031ec31e06fd3c9739e9fb48 answers_sha256=5623e9d6ca222c84ea4450dc453ea0667206ac93d27f4848e667da281353378c unknown_commands=0
2026-12-02 15:41:32 UTC  DONE  all conditions hold
```
