# How the run worked: P79_25_79_246

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_25_79_246

Page: cote 79, scan 246. Written by tools/done.py from out/progress.log, 2026-12-02 08:41:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:15:30 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=23
2026-12-02 08:22:57 UTC  CROP  P01 P01_c01.jpg scan_box=520,241,795,385 size=700x367
2026-12-02 08:22:57 UTC  CROP  P01 P01_c02.jpg scan_box=1167,255,1657,369 size=700x163
2026-12-02 08:22:57 UTC  CROP  P02 P02_c01.jpg scan_box=1082,369,1473,465 size=700x172
2026-12-02 08:22:57 UTC  CROP  P03 P03_c01.jpg scan_box=278,591,383,676 size=700x567
2026-12-02 08:22:58 UTC  CROP  P04 P04_c01.jpg scan_box=930,533,1623,614 size=700x82
2026-12-02 08:22:58 UTC  CROP  P05 P05_c01.jpg scan_box=987,592,1578,709 size=700x139
2026-12-02 08:22:58 UTC  CROP  P05 P05_c02.jpg scan_box=271,762,579,1004 size=700x550
2026-12-02 08:22:58 UTC  CROP  P06 P06_c01.jpg scan_box=560,781,1087,931 size=700x199
2026-12-02 08:22:58 UTC  CROP  P06 P06_c02.jpg scan_box=1092,753,1678,908 size=700x185
2026-12-02 08:22:58 UTC  CROP  P07 P07_c01.jpg scan_box=657,911,1196,1021 size=700x143
2026-12-02 08:22:59 UTC  CROP  P09 P09_c01.jpg scan_box=1182,1071,1296,1200 size=619x700
2026-12-02 08:22:59 UTC  CROP  P10 P10_c01.jpg scan_box=586,1253,967,1343 size=700x165
2026-12-02 08:22:59 UTC  CROP  P10 P10_c02.jpg scan_box=980,1195,1208,1303 size=700x332
2026-12-02 08:22:59 UTC  CROP  P11 P11_c01.jpg scan_box=666,1430,988,1522 size=700x200
2026-12-02 08:22:59 UTC  CROP  P12 P12_c01.jpg scan_box=288,1592,456,1666 size=700x308
2026-12-02 08:23:00 UTC  CROP  P13 P13_c01.jpg scan_box=924,1532,1180,1725 size=700x528
2026-12-02 08:23:00 UTC  CROP  P13 P13_c02.jpg scan_box=1271,1612,1620,1722 size=700x221
2026-12-02 08:23:00 UTC  CROP  P14 P14_c01.jpg scan_box=961,1723,1587,1916 size=700x216
2026-12-02 08:23:00 UTC  CROP  P15 P15_c01.jpg scan_box=742,1897,933,1992 size=700x348
2026-12-02 08:23:00 UTC  CROP  P19 P19_c01.jpg scan_box=956,2086,1479,2183 size=700x130
2026-12-02 08:24:48 UTC  READINGS  places=15 letters=30 seen_sha256=81a0edba7faf8345da5b78a4f5b38d6d70d63dde444772eb47eb316f3463a62c
2026-12-02 08:27:13 UTC  CROP  P13 P13_c03.jpg scan_box=532,1662,686,1863 size=536x700
2026-12-02 08:30:10 UTC  APPLY  places=15 changed=7 page_sha256=0d17e4c44084a9c5aad6847ffcb92a95b886203bdad0e4dab0308a5baa4658b6 answers_sha256=f386860306eae3f368bc3ba3f701c661f255ae55df0f32fcbc87f80a30eca416 unknown_commands=0
2026-12-02 08:30:10 UTC  DONE  all conditions hold
2026-12-02 08:40:13 UTC  APPLY  places=15 changed=7 page_sha256=3d5bcd04cecf3cff564b8c0e4935855ccaaa95ed82def8a03a0a4212f1c06249 answers_sha256=a9f9fc7770d881281dc8116832e4fd43e10c7f821c14307b1b67a74957348f9c unknown_commands=0
2026-12-02 08:40:13 UTC  DONE  all conditions hold
2026-12-02 08:41:29 UTC  DONE  all conditions hold
```
