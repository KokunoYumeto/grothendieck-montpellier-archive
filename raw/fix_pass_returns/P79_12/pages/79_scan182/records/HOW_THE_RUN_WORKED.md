# How the run worked: P79_12_79_182

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_12_79_182

Page: cote 79, scan 182. Written by tools/done.py from out/progress.log, 2026-12-02 08:38:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:20:56 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=21
2026-12-02 08:22:44 UTC  CROP  P01 P01_c01.jpg scan_box=460,76,746,149 size=700x179
2026-12-02 08:22:44 UTC  CROP  P02 P02_c01.jpg scan_box=1102,81,1307,150 size=700x236
2026-12-02 08:22:44 UTC  CROP  P03 P03_c01.jpg scan_box=428,278,535,341 size=700x412
2026-12-02 08:22:44 UTC  CROP  P04 P04_c01.jpg scan_box=690,472,875,548 size=700x288
2026-12-02 08:22:45 UTC  CROP  P04 P04_c02.jpg scan_box=988,436,1125,538 size=700x521
2026-12-02 08:22:45 UTC  CROP  P05 P05_c01.jpg scan_box=1242,885,1474,982 size=700x293
2026-12-02 08:22:45 UTC  CROP  P05 P05_c02.jpg scan_box=376,995,585,1084 size=700x298
2026-12-02 08:22:45 UTC  CROP  P06 P06_c01.jpg scan_box=305,1326,406,1416 size=700x624
2026-12-02 08:22:45 UTC  CROP  P09 P09_c01.jpg scan_box=1000,1393,1246,1504 size=700x316
2026-12-02 08:22:45 UTC  CROP  P11 P11_c01.jpg scan_box=1205,1485,1327,1574 size=700x511
2026-12-02 08:22:46 UTC  CROP  P16 P16_c01.jpg scan_box=524,2074,640,2142 size=700x410
2026-12-02 08:22:46 UTC  CROP  P17 P17_c01.jpg scan_box=805,2048,924,2126 size=700x459
2026-12-02 08:22:46 UTC  CROP  P18 P18_c01.jpg scan_box=627,2124,787,2211 size=700x381
2026-12-02 08:22:46 UTC  CROP  P19 P19_c01.jpg scan_box=1249,2117,1435,2182 size=700x245
2026-12-02 08:22:46 UTC  CROP  P20 P20_c01.jpg scan_box=529,2192,659,2281 size=700x479
2026-12-02 08:22:46 UTC  CROP  P21 P21_c01.jpg scan_box=1056,2173,1207,2270 size=700x450
2026-12-02 08:24:54 UTC  READINGS  places=14 letters=27 seen_sha256=82bf3f7dfab5c021388141ebd4fd05e6307996a0d7f396f1bb9b642e0b79d85a
2026-12-02 08:30:13 UTC  APPLY  places=14 changed=5 page_sha256=de38ff015e47b8040d4be49392c3ad6a8ca0bcf1360a001b963f4b1082478521 answers_sha256=76b62a6459627fb720ef4e4b7aab1aaa5131c4e45d984384a1ffb8a72ae38111 unknown_commands=0
2026-12-02 08:30:13 UTC  DONE  all conditions hold
2026-12-02 08:38:48 UTC  APPLY  places=14 changed=5 page_sha256=de38ff015e47b8040d4be49392c3ad6a8ca0bcf1360a001b963f4b1082478521 answers_sha256=b3bbefb68db3d57eabdb102ba73496bedcc36bedbc065edec5994da030015ada unknown_commands=0
2026-12-02 08:38:48 UTC  DONE  all conditions hold
```
