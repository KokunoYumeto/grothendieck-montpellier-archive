# How the run worked: P78_05_78_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_05_78_026

Page: cote 78, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 08:24:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:11:31 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=16
2026-12-02 08:12:48 UTC  CROP  P02 P02_c01.jpg scan_box=1242,106,1378,174 size=700x350
2026-12-02 08:12:48 UTC  CROP  P04 P04_c01.jpg scan_box=1181,324,1463,396 size=700x179
2026-12-02 08:12:49 UTC  CROP  P05 P05_c01.jpg scan_box=1023,388,1171,501 size=700x534
2026-12-02 08:12:49 UTC  CROP  P06 P06_c01.jpg scan_box=1188,496,1346,574 size=700x346
2026-12-02 08:12:49 UTC  CROP  P07 P07_c01.jpg scan_box=1273,585,1378,645 size=700x400
2026-12-02 08:12:49 UTC  CROP  P08 P08_c01.jpg scan_box=834,792,1144,878 size=700x194
2026-12-02 08:12:49 UTC  CROP  P10 P10_c01.jpg scan_box=661,1523,817,1610 size=700x390
2026-12-02 08:12:49 UTC  CROP  P11 P11_c01.jpg scan_box=671,1597,1077,1689 size=700x159
2026-12-02 08:12:49 UTC  CROP  P12 P12_c01.jpg scan_box=308,1763,767,1893 size=700x198
2026-12-02 08:12:50 UTC  CROP  P13 P13_c01.jpg scan_box=1048,1931,1207,2006 size=700x330
2026-12-02 08:12:50 UTC  CROP  P14 P14_c01.jpg scan_box=1209,2065,1549,2138 size=700x150 on=G05
2026-12-02 08:12:50 UTC  CROP  P15 P15_c01.jpg scan_box=905,2176,1053,2250 size=700x350 on=G05
2026-12-02 08:12:50 UTC  CROP  P16 P16_c01.jpg scan_box=399,2261,847,2344 size=700x130
2026-12-02 08:12:50 UTC  CROP  P06 P06_c02.jpg scan_box=814,491,1194,643 size=700x280
2026-12-02 08:12:50 UTC  CROP  P03 P03_c01.jpg scan_box=310,201,854,304 size=700x133
2026-12-02 08:13:54 UTC  READINGS  places=13 letters=25 seen_sha256=92b5583522f9c79b38beb3ab32bced8ee80f792a28a6f8904eddaa4fac054caa
2026-12-02 08:15:02 UTC  CROP  P12 P12_c02.jpg scan_box=1432,1686,1636,1756 size=700x240
2026-12-02 08:17:27 UTC  APPLY  places=13 changed=2 page_sha256=18b6dff22d9d451cd6e0e1883360200ecdf70b1af7966e63ae7529762c0faa26 answers_sha256=e9dd5e3ed78be48e7e5c440aacd33eb08de7da0210873f2ceb2c1f43cd7e62a2 unknown_commands=0
2026-12-02 08:17:28 UTC  DONE  all conditions hold
2026-12-02 08:24:18 UTC  DONE  all conditions hold
```
