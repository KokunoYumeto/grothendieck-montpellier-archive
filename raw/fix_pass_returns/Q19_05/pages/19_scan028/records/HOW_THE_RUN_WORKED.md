# How the run worked: Q19_05_19_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_05_19_028

Page: cote 19, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 12:32:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:22:40 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=16
2026-12-02 12:23:01 UTC  CROP  P02 P02_c01.jpg scan_box=1281,91,1550,197 size=700x276
2026-12-02 12:23:01 UTC  CROP  P03 P03_c01.jpg scan_box=973,173,1200,288 size=700x355
2026-12-02 12:23:01 UTC  CROP  P04 P04_c01.jpg scan_box=1328,218,1594,314 size=700x253
2026-12-02 12:23:02 UTC  CROP  P05 P05_c01.jpg scan_box=756,311,1325,398 size=700x107
2026-12-02 12:23:02 UTC  CROP  P06 P06_c01.jpg scan_box=1351,303,1506,381 size=700x352
2026-12-02 12:23:02 UTC  CROP  P07 P07_c01.jpg scan_box=1117,400,1289,490 size=700x366
2026-12-02 12:23:02 UTC  CROP  P09 P09_c01.jpg scan_box=990,606,1095,679 size=700x487
2026-12-02 12:23:03 UTC  CROP  P10 P10_c01.jpg scan_box=589,706,997,790 size=700x144
2026-12-02 12:23:03 UTC  CROP  P10 P10_c02.jpg scan_box=586,775,698,861 size=700x538
2026-12-02 12:23:03 UTC  CROP  P10 P10_c03.jpg scan_box=1388,827,1617,898 size=700x217
2026-12-02 12:23:04 UTC  CROP  P11 P11_c01.jpg scan_box=582,907,695,1023 size=682x700
2026-12-02 12:23:04 UTC  CROP  P11 P11_c02.jpg scan_box=1219,1040,1557,1134 size=700x195
2026-12-02 12:23:04 UTC  CROP  P12 P12_c01.jpg scan_box=486,1167,600,1251 size=700x516
2026-12-02 12:23:04 UTC  CROP  P15 P15_c01.jpg scan_box=486,1355,799,1431 size=700x170
2026-12-02 12:23:04 UTC  CROP  P16 P16_c01.jpg scan_box=348,1556,679,1646 size=700x190
2026-12-02 12:25:00 UTC  READINGS  places=12 letters=24 seen_sha256=eed09300c419b760437dc147cfa90c6147a3a857bf851ed957bec542e5ee1774
2026-12-02 12:26:50 UTC  APPLY  places=12 changed=5 page_sha256=ac4349e409ed39c8cae35a74057a73e287c8d7ef76bb0f67fda3d0e4cf2045e7 answers_sha256=53d285ff76c4d50ee939fef563fca40021e71d95aadf6b19bde8b8ea8513ca8a unknown_commands=0
2026-12-02 12:26:50 UTC  DONE  all conditions hold
2026-12-02 12:32:40 UTC  DONE  all conditions hold
```
