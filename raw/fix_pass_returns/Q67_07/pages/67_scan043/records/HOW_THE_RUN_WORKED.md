# How the run worked: Q67_07_67_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_07_67_043

Page: cote 67, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| changed, without a close-up | 1 |
| kept, on a close-up | 8 |

Changed without a close-up: P02 (none (G02 x1.00)).

## The log

```
2026-12-02 12:44:11 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=15
2026-12-02 12:45:22 UTC  CROP  P01 P01_c01.jpg scan_box=661,123,1154,213 size=700x128
2026-12-02 12:45:22 UTC  CROP  P03 P03_c01.jpg scan_box=591,797,921,884 size=700x185
2026-12-02 12:45:22 UTC  CROP  P04 P04_c01.jpg scan_box=186,992,404,1103 size=700x356
2026-12-02 12:45:23 UTC  CROP  P04 P04_c02.jpg scan_box=1213,904,1340,994 size=700x496
2026-12-02 12:45:23 UTC  CROP  P05 P05_c01.jpg scan_box=355,1067,723,1156 size=700x169
2026-12-02 12:45:23 UTC  CROP  P06 P06_c01.jpg scan_box=191,1201,533,1288 size=700x178
2026-12-02 12:45:23 UTC  CROP  P07 P07_c01.jpg scan_box=849,1410,1017,1510 size=700x417
2026-12-02 12:45:24 UTC  CROP  P08 P08_c01.jpg scan_box=354,1697,431,1793 size=561x700
2026-12-02 12:45:24 UTC  CROP  P09 P09_c01.jpg scan_box=1088,1692,1388,1795 size=700x240
2026-12-02 12:45:24 UTC  CROP  P10 P10_c01.jpg scan_box=1107,1785,1293,1893 size=700x406
2026-12-02 12:45:24 UTC  CROP  P11 P11_c01.jpg scan_box=198,1923,304,2041 size=629x700
2026-12-02 12:45:25 UTC  CROP  P11 P11_c02.jpg scan_box=655,1934,900,2052 size=700x337
2026-12-02 12:45:25 UTC  CROP  P12 P12_c01.jpg scan_box=807,2075,907,2172 size=700x679
2026-12-02 12:45:25 UTC  CROP  P13 P13_c01.jpg scan_box=959,2099,1222,2181 size=700x218
2026-12-02 12:45:25 UTC  CROP  P15 P15_c01.jpg scan_box=828,2482,1295,2613 size=700x196
2026-12-02 12:46:09 UTC  CROP  X01 X01_c01.jpg scan_box=155,483,836,650 size=700x172 on=page.jpg
2026-12-02 12:46:09 UTC  CROP  X01 X01_c02.jpg scan_box=789,488,1470,655 size=700x172 on=page.jpg
2026-12-02 12:47:32 UTC  READINGS  places=14 letters=28 seen_sha256=10c1f4f8602ce44a015dff6738a1e0c2d26a5b956c80eed4c2da59ccb29cec45
2026-12-02 12:50:14 UTC  APPLY  places=14 changed=6 page_sha256=a1a120d85f8f68f6aa7b238c9d12dc73ff35dfb41bae612ad844fe4944089385 answers_sha256=618c7bc799515e1e7b3397e42570647907faff0131e14c58f0efb42cf7148802 unknown_commands=0
2026-12-02 12:50:14 UTC  DONE  all conditions hold
2026-12-02 12:52:34 UTC  DONE  all conditions hold
```
