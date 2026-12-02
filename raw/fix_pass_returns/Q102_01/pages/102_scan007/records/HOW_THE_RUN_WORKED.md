# How the run worked: Q102_01_102_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q102_01_102_007

Page: cote 102, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 08:48:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:39:37 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=29
2026-12-02 08:40:48 UTC  CROP  P01 P01_c01.jpg scan_box=265,310,715,369 size=700x92
2026-12-02 08:40:49 UTC  CROP  P04 P04_c01.jpg scan_box=855,485,1107,573 size=700x244
2026-12-02 08:40:49 UTC  CROP  P05 P05_c01.jpg scan_box=1523,521,1646,577 size=700x319
2026-12-02 08:40:49 UTC  CROP  P06 P06_c01.jpg scan_box=988,662,1129,719 size=700x283
2026-12-02 08:40:49 UTC  CROP  P07 P07_c01.jpg scan_box=401,732,487,787 size=700x448
2026-12-02 08:40:49 UTC  CROP  P09 P09_c01.jpg scan_box=820,915,880,961 size=700x537
2026-12-02 08:40:49 UTC  CROP  P11 P11_c01.jpg scan_box=1594,1031,1672,1084 size=700x476
2026-12-02 08:40:50 UTC  CROP  P16 P16_c01.jpg scan_box=847,1172,975,1233 size=700x334
2026-12-02 08:40:50 UTC  CROP  P18 P18_c01.jpg scan_box=589,1308,693,1367 size=700x397
2026-12-02 08:40:50 UTC  CROP  P20 P20_c01.jpg scan_box=1014,1376,1330,1441 size=700x144
2026-12-02 08:40:50 UTC  CROP  P21 P21_c01.jpg scan_box=260,1435,636,1523 size=700x164
2026-12-02 08:40:50 UTC  CROP  P21 P21_c02.jpg scan_box=615,1432,1042,1517 size=700x139
2026-12-02 08:40:50 UTC  CROP  P22 P22_c01.jpg scan_box=258,1522,393,1580 size=700x301
2026-12-02 08:40:50 UTC  CROP  P23 P23_c01.jpg scan_box=939,1508,1026,1589 size=700x652
2026-12-02 08:40:51 UTC  CROP  P27 P27_c01.jpg scan_box=519,1591,730,1646 size=700x182
2026-12-02 08:40:51 UTC  CROP  P28 P28_c01.jpg scan_box=334,1663,427,1722 size=700x444
2026-12-02 08:42:32 UTC  READINGS  places=17 letters=34 seen_sha256=88e74356aaefa2889f1def2be8a5197d4d2703ff0af0c88c24dd559c2a67b470
2026-12-02 08:44:24 UTC  CROP  P09 P09_c02.jpg scan_box=1371,875,1606,933 size=700x173
2026-12-02 08:44:24 UTC  CROP  X01 X01_c01.jpg scan_box=614,734,693,791 size=700x505 on=G02
2026-12-02 08:46:21 UTC  APPLY  places=17 changed=6 page_sha256=b3c497fd07e6840a4326e2e50ae8a6bcf16efc71b6da2244978574ff0975f12a answers_sha256=90ca016bb9efd694bc1afad8bd7888ab2690976efbccc2b0ea4a467b52d918b0 unknown_commands=0
2026-12-02 08:46:21 UTC  DONE  all conditions hold
2026-12-02 08:48:13 UTC  DONE  all conditions hold
```
