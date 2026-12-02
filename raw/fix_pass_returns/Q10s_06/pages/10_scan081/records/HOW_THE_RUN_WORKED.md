# How the run worked: Q10s_06_10_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_06_10_081

Page: cote 10, scan 81. Written by tools/done.py from out/progress.log, 2026-12-02 16:06:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:59:35 UTC  PLACES  places=9 pictures=7 his=0 placed_by_map=31
2026-12-02 16:00:56 UTC  CROP  P04 P04_c01.jpg scan_box=262,263,364,331 size=700x467
2026-12-02 16:00:56 UTC  CROP  P10 P10_c01.jpg scan_box=264,746,350,807 size=700x497
2026-12-02 16:00:56 UTC  CROP  P12 P12_c01.jpg scan_box=261,815,333,873 size=700x564
2026-12-02 16:00:56 UTC  CROP  P14 P14_c01.jpg scan_box=942,812,1039,872 size=700x433
2026-12-02 16:00:56 UTC  CROP  P19 P19_c01.jpg scan_box=328,1410,464,1469 size=700x304
2026-12-02 16:00:56 UTC  CROP  P20 P20_c01.jpg scan_box=468,1411,583,1467 size=700x341
2026-12-02 16:00:57 UTC  CROP  P21 P21_c01.jpg scan_box=672,1413,732,1464 size=700x595
2026-12-02 16:00:57 UTC  CROP  P27 P27_c01.jpg scan_box=824,1828,900,1893 size=700x599
2026-12-02 16:00:57 UTC  CROP  P30 P30_c01.jpg scan_box=1240,2000,1333,2095 size=685x700
2026-12-02 16:00:57 UTC  CROP  X01 X01_c01.jpg scan_box=1295,2000,1384,2102 size=611x700 on=G07
2026-12-02 16:00:57 UTC  CROP  P28 P28_c01.jpg scan_box=627,1949,763,2039 size=700x463 on=G07
2026-12-02 16:01:50 UTC  READINGS  places=9 letters=9 seen_sha256=226548f4c0809c356bad7e3e7e3aab0ec50d76b7f80793f04f0efc1564b7e767
2026-12-02 16:06:15 UTC  APPLY  places=9 changed=9 page_sha256=7f3829e7e85d1bcaf8db6cf865aef0aafb1ccdbae4c6538692c983c68c386713 answers_sha256=47af3b05b1a385ecf33d17871397a15a2eb65223f7049f70ee06e3d12ab51a50 unknown_commands=0
2026-12-02 16:06:15 UTC  DONE  all conditions hold
```
