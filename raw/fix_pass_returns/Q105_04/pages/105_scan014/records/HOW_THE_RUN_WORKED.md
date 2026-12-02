# How the run worked: Q105_04_105_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_04_105_014

Page: cote 105, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 09:35:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 6 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 9 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| changed, without a close-up | 1 |
| kept, on a close-up | 9 |

Changed without a close-up: P10 (none (G06 x0.62)).

## The log

```
2026-12-02 08:59:07 UTC  PLACES  places=14 pictures=7 his=0 placed_by_map=19
2026-12-02 09:00:03 UTC  CROP  P01 P01_c01.jpg scan_box=452,139,899,255 size=700x182
2026-12-02 09:00:04 UTC  CROP  P01 P01_c02.jpg scan_box=809,233,1188,405 size=700x318
2026-12-02 09:00:04 UTC  CROP  P01 P01_c03.jpg scan_box=1172,139,1725,250 size=700x141
2026-12-02 09:00:04 UTC  CROP  P02 P02_c01.jpg scan_box=489,582,970,749 size=700x243
2026-12-02 09:00:04 UTC  CROP  P03 P03_c01.jpg scan_box=879,731,1273,832 size=700x179
2026-12-02 09:00:04 UTC  CROP  P04 P04_c01.jpg scan_box=1388,731,1722,832 size=700x212
2026-12-02 09:00:04 UTC  CROP  P05 P05_c01.jpg scan_box=1546,896,1898,1021 size=700x249
2026-12-02 09:00:05 UTC  CROP  P08 P08_c01.jpg scan_box=1071,1677,1188,1779 size=700x610
2026-12-02 09:00:05 UTC  CROP  P09 P09_c01.jpg scan_box=697,1943,1001,2047 size=700x239
2026-12-02 09:00:05 UTC  CROP  P11 P11_c01.jpg scan_box=1198,2129,1539,2243 size=700x234
2026-12-02 09:00:05 UTC  CROP  P12 P12_c01.jpg scan_box=810,2280,1049,2394 size=700x334
2026-12-02 09:00:05 UTC  CROP  P14 P14_c01.jpg scan_box=1743,2380,2132,2468 size=700x158
2026-12-02 09:00:05 UTC  CROP  P16 P16_c01.jpg scan_box=1279,2543,1440,2640 size=700x422
2026-12-02 09:00:05 UTC  CROP  P19 P19_c01.jpg scan_box=1413,2793,1859,2914 size=700x190
2026-12-02 09:00:06 UTC  CROP  P20 P20_c01.jpg scan_box=1858,728,2173,906 size=700x396 on=G02
2026-12-02 09:00:52 UTC  READINGS  places=14 letters=26 seen_sha256=8f81e5a348d5209f854701b7e3998cc6c527435ff3e28510a95f84458f7b4095
2026-12-02 09:01:26 UTC  CROP  P01 P01_c04.jpg scan_box=458,389,799,559 size=700x349 on=G02
2026-12-02 09:01:26 UTC  CROP  P09 P09_c02.jpg scan_box=699,1944,838,2029 size=700x428
2026-12-02 09:02:42 UTC  APPLY  places=14 changed=5 page_sha256=19efcaa10c5102f90512652bd9afd930244a6d6d516b305a0ff547bf9acdd1c0 answers_sha256=a611675029c50dcf8ebaa2ae7ab60bfe50bd305d4af62236932bc183cc09d100 unknown_commands=0
2026-12-02 09:02:42 UTC  DONE  all conditions hold
2026-12-02 09:35:19 UTC  DONE  all conditions hold
```
