# How the run worked: Q156x4s_01_156-4_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_01_156-4_016

Page: cote 156-4, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 15:57:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: P15 (none (G02 x0.59)).

## The log

```
2026-12-02 15:53:32 UTC  PLACES  places=10 pictures=2 his=0 placed_by_map=15
2026-12-02 15:54:23 UTC  CROP  P01 P01_c01.jpg scan_box=1083,125,1194,214 size=700x561
2026-12-02 15:54:23 UTC  CROP  P02 P02_c01.jpg scan_box=1422,212,1548,307 size=700x528
2026-12-02 15:54:23 UTC  CROP  P03 P03_c01.jpg scan_box=355,292,475,430 size=609x700
2026-12-02 15:54:23 UTC  CROP  P04 P04_c01.jpg scan_box=698,387,1402,507 size=700x119
2026-12-02 15:54:23 UTC  CROP  P04 P04_c02.jpg scan_box=753,435,1653,528 size=700x72
2026-12-02 15:54:23 UTC  CROP  P05 P05_c01.jpg scan_box=1097,490,1631,580 size=700x118
2026-12-02 15:54:23 UTC  CROP  P10 P10_c01.jpg scan_box=266,1208,904,1374 size=700x182
2026-12-02 15:54:24 UTC  CROP  P10 P10_c02.jpg scan_box=939,1186,1528,1347 size=700x191
2026-12-02 15:54:24 UTC  CROP  P11 P11_c01.jpg scan_box=392,1426,965,1536 size=700x134
2026-12-02 15:54:24 UTC  CROP  P12 P12_c01.jpg scan_box=246,1490,946,1669 size=700x179
2026-12-02 15:54:24 UTC  CROP  P13 P13_c01.jpg scan_box=291,1584,1226,1731 size=700x110
2026-12-02 15:54:24 UTC  CROP  X01 X01_c01.jpg scan_box=560,347,811,444 size=700x271 on=G01
2026-12-02 15:55:25 UTC  READINGS  places=10 letters=14 seen_sha256=39ff9558741fdb6c983de21eacf44225bd6118d6a4c9cee56b312fdb1776974b
2026-12-02 15:56:04 UTC  CROP  X02 X02_c01.jpg scan_box=15,1534,307,1986 size=452x700 on=G02
2026-12-02 15:57:34 UTC  APPLY  places=10 changed=4 page_sha256=86f2041fa5e3c0876b2f57fc01582a9c7525b7ecfd7a1e395b093eb8e8f1b932 answers_sha256=f3958d6ffffee766fcba951d70682cbf1211b40a90935828c02b2ca95bb86755 unknown_commands=0
2026-12-02 15:57:35 UTC  DONE  all conditions hold
```
