# How the run worked: Q80_09_80_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_09_80_055

Page: cote 80, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 12:12:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:01:58 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=16
2026-12-02 12:02:47 UTC  CROP  P03 P03_c01.jpg scan_box=1437,156,1673,247 size=700x270
2026-12-02 12:02:47 UTC  CROP  P05 P05_c01.jpg scan_box=1293,232,1357,307 size=597x700
2026-12-02 12:02:48 UTC  CROP  P06 P06_c01.jpg scan_box=290,358,405,442 size=700x511
2026-12-02 12:02:48 UTC  CROP  P07 P07_c01.jpg scan_box=418,334,731,463 size=700x288
2026-12-02 12:02:48 UTC  CROP  P09 P09_c01.jpg scan_box=1398,325,1636,404 size=700x232
2026-12-02 12:02:48 UTC  CROP  P11 P11_c01.jpg scan_box=1017,993,1359,1082 size=700x182
2026-12-02 12:02:48 UTC  CROP  P12 P12_c01.jpg scan_box=278,1143,522,1250 size=700x307
2026-12-02 12:02:49 UTC  CROP  P13 P13_c01.jpg scan_box=702,1120,922,1222 size=700x325
2026-12-02 12:02:49 UTC  CROP  P14 P14_c01.jpg scan_box=1060,1057,1257,1158 size=700x359
2026-12-02 12:02:49 UTC  CROP  P15 P15_c01.jpg scan_box=292,1347,508,1469 size=700x395
2026-12-02 12:02:49 UTC  CROP  P16 P16_c01.jpg scan_box=1458,1641,1597,1729 size=700x443
2026-12-02 12:04:12 UTC  READINGS  places=11 letters=20 seen_sha256=88c6ec575e5b57e3cad8d9501715fd99c2554271b6615dda648c60e75b328446
2026-12-02 12:05:47 UTC  CROP  P07 P07_c02.jpg scan_box=929,432,1025,545 size=595x700 on=G01
2026-12-02 12:05:47 UTC  CROP  P07 P07_c03.jpg scan_box=413,456,491,554 size=557x700 on=G01
2026-12-02 12:07:23 UTC  APPLY  places=11 changed=7 page_sha256=50b154fad2605efdfe6b8a835cf4edc2eddc3bf1485d632caabd15ce305a972d answers_sha256=59905a9c0b37ec5835aaadb5ab281c38a86d6b4089a368464cab6c7f37c596ff unknown_commands=0
2026-12-02 12:07:23 UTC  DONE  all conditions hold
2026-12-02 12:11:28 UTC  APPLY  places=11 changed=7 page_sha256=e00449236e3ad0ec5d744270b5a330d5cebabaca5aecde37df7f7cba3f221a58 answers_sha256=f9923906c3210ab357bb859b61e1d0d41a9b41dd6538daf9b933ba1d7ec7713c unknown_commands=0
2026-12-02 12:11:28 UTC  DONE  all conditions hold
2026-12-02 12:12:57 UTC  DONE  all conditions hold
```
