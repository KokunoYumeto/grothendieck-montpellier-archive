# How the run worked: Q14_07_14_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_07_14_083

Page: cote 14, scan 83. Written by tools/done.py from out/progress.log, 2026-12-02 13:18:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:55:31 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=20
2026-12-02 12:56:41 UTC  CROP  P01 P01_c01.jpg scan_box=547,82,717,179 size=700x399
2026-12-02 12:56:41 UTC  CROP  P02 P02_c01.jpg scan_box=1029,108,1403,184 size=700x142
2026-12-02 12:56:42 UTC  CROP  P03 P03_c01.jpg scan_box=173,314,588,402 size=700x148
2026-12-02 12:56:42 UTC  CROP  P03 P03_c02.jpg scan_box=841,302,1291,400 size=700x152
2026-12-02 12:56:42 UTC  CROP  P04 P04_c01.jpg scan_box=235,406,554,540 size=700x294
2026-12-02 12:56:43 UTC  CROP  P04 P04_c02.jpg scan_box=575,395,1094,530 size=700x182
2026-12-02 12:56:43 UTC  CROP  P05 P05_c01.jpg scan_box=180,736,237,811 size=532x700
2026-12-02 12:56:43 UTC  CROP  P07 P07_c01.jpg scan_box=711,812,885,887 size=700x302
2026-12-02 12:56:43 UTC  CROP  P10 P10_c01.jpg scan_box=627,911,900,1033 size=700x313
2026-12-02 12:56:44 UTC  CROP  P12 P12_c01.jpg scan_box=677,1151,988,1295 size=700x324
2026-12-02 12:56:44 UTC  CROP  P13 P13_c01.jpg scan_box=1172,1133,1462,1285 size=700x367
2026-12-02 12:56:44 UTC  CROP  P15 P15_c01.jpg scan_box=965,1453,1129,1534 size=700x346
2026-12-02 12:56:45 UTC  CROP  P19 P19_c01.jpg scan_box=888,1786,1174,1878 size=700x225
2026-12-02 12:56:45 UTC  CROP  P19 P19_c02.jpg scan_box=547,1933,788,2058 size=700x363
2026-12-02 12:56:45 UTC  CROP  P20 P20_c01.jpg scan_box=816,2029,1277,2120 size=700x138
2026-12-02 12:58:22 UTC  CROP  P20 P20_c02.jpg scan_box=821,2025,918,2080 size=700x397
2026-12-02 12:58:58 UTC  READINGS  places=12 letters=23 seen_sha256=dfa9dbf9aa9ed8c10fcf5964ad8f23d4fa757ca0551ec15d1a68218d03545287
2026-12-02 13:01:54 UTC  APPLY  places=12 changed=6 page_sha256=d2a4e3945b41e8ac02e38a4b17aa2b690ea27b0dc3ad8adb92987a350370e918 answers_sha256=90c641a0a311cabccaa5c5b2d59ce1ab9fdc03ea1e27f2615f8e287f54ab1cfb unknown_commands=0
2026-12-02 13:01:55 UTC  DONE  all conditions hold
2026-12-02 13:18:46 UTC  DONE  all conditions hold
```
