# How the run worked: Q138_01_138_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_01_138_009

Page: cote 138, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 13:21:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:55:34 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=13
2026-12-02 13:03:59 UTC  CROP  P01 P01_c01.jpg scan_box=319,42,446,123 size=700x446
2026-12-02 13:04:00 UTC  CROP  P02 P02_c01.jpg scan_box=1198,41,1545,150 size=700x220
2026-12-02 13:04:00 UTC  CROP  P04 P04_c01.jpg scan_box=583,259,1063,471 size=700x309 on=page.jpg
2026-12-02 13:04:00 UTC  CROP  P05 P05_c01.jpg scan_box=677,507,1126,662 size=700x242
2026-12-02 13:04:01 UTC  CROP  P09 P09_c01.jpg scan_box=302,920,580,1018 size=700x247
2026-12-02 13:04:01 UTC  CROP  P10 P10_c01.jpg scan_box=647,1034,984,1259 size=700x467
2026-12-02 13:04:02 UTC  CROP  P11 P11_c01.jpg scan_box=384,1422,909,1544 size=700x163
2026-12-02 13:04:02 UTC  CROP  P11 P11_c02.jpg scan_box=392,1517,850,1634 size=700x179
2026-12-02 13:04:02 UTC  CROP  P11 P11_c03.jpg scan_box=381,1617,908,1773 size=700x207
2026-12-02 13:04:03 UTC  CROP  P11 P11_c04.jpg scan_box=1174,1506,1529,1650 size=700x284
2026-12-02 13:04:03 UTC  CROP  P12 P12_c01.jpg scan_box=362,2089,534,2167 size=700x317
2026-12-02 13:04:03 UTC  CROP  P13 P13_c01.jpg scan_box=745,2097,1245,2240 size=700x200
2026-12-02 13:04:03 UTC  CROP  P14 P14_c01.jpg scan_box=34,1425,281,1689 size=655x700
2026-12-02 13:04:04 UTC  CROP  X01 X01_c01.jpg scan_box=857,1837,955,1902 size=700x464 on=G04
2026-12-02 13:05:10 UTC  READINGS  places=10 letters=20 seen_sha256=84bb1a96c712fd49a1f7b3fcc8bad6aafda937eb3849802c359563c6dc391c58
2026-12-02 13:16:56 UTC  APPLY  places=10 changed=7 page_sha256=f4d6f56e1a3311c4296ba4774164355240f900c05adbc9245ad58f88e449a27c answers_sha256=ec163db8d8e0fc37d21cf0623e3df8aad2cea6feeec23902bf227f636481e9bf unknown_commands=0
2026-12-02 13:16:56 UTC  DONE  all conditions hold
2026-12-02 13:21:37 UTC  DONE  all conditions hold
```
