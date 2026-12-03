# How the run worked: Q157x2_66_157-2_331

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_66_157-2_331

Page: cote 157-2, scan 331. Written by tools/done.py from out/progress.log, 2026-12-03 16:07:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:56:51 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=23
2026-12-03 15:57:59 UTC  CROP  P03 P03_c01.jpg scan_box=457,298,807,380 size=700x164
2026-12-03 15:58:00 UTC  CROP  P04 P04_c01.jpg scan_box=479,448,696,614 size=700x535
2026-12-03 15:58:00 UTC  CROP  P07 P07_c01.jpg scan_box=1100,684,1210,783 size=700x630
2026-12-03 15:58:00 UTC  CROP  P08 P08_c01.jpg scan_box=497,860,1122,984 size=700x139
2026-12-03 15:58:00 UTC  CROP  P11 P11_c01.jpg scan_box=246,1329,463,1415 size=700x277
2026-12-03 15:58:01 UTC  CROP  P12 P12_c01.jpg scan_box=655,1289,812,1368 size=700x352
2026-12-03 15:58:01 UTC  CROP  P14 P14_c01.jpg scan_box=1348,1194,1434,1328 size=449x700
2026-12-03 15:58:01 UTC  CROP  P17 P17_c01.jpg scan_box=214,1575,458,1715 size=700x402
2026-12-03 15:58:01 UTC  CROP  P19 P19_c01.jpg scan_box=1037,1653,1130,1756 size=632x700
2026-12-03 15:58:02 UTC  CROP  P20 P20_c01.jpg scan_box=1216,1844,1355,1905 size=700x307
2026-12-03 15:58:02 UTC  CROP  P23 P23_c01.jpg scan_box=792,2215,957,2299 size=700x356
2026-12-03 15:59:28 UTC  READINGS  places=11 letters=11 seen_sha256=e6310fa710c882f356f00f7e734fae50650e507c0aaff9b999242537cedc87ab
2026-12-03 16:01:08 UTC  CROP  P04 P04_c02.jpg scan_box=947,376,1233,443 size=700x164
2026-12-03 16:01:09 UTC  CROP  P14 P14_c02.jpg scan_box=890,1350,1335,1444 size=700x148
2026-12-03 16:01:09 UTC  CROP  P23 P23_c02.jpg scan_box=1454,1525,1599,1604 size=700x381 on=G03
2026-12-03 16:01:48 UTC  APPLY  places=11 changed=9 page_sha256=6beecd31144477553cd40a606f7751f8a47bc37e05a81e0717084228abdc4d54 answers_sha256=08330c74a913e25209f521471d08d78b0bc43f122163bfe600782e3809f50cb6 unknown_commands=0
2026-12-03 16:01:48 UTC  DONE  all conditions hold
2026-12-03 16:07:40 UTC  DONE  all conditions hold
```
