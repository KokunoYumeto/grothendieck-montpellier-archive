# How the run worked: Q19_10_19_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_10_19_058

Page: cote 19, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 13:44:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:22:20 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=11
2026-12-02 13:23:32 UTC  CROP  P01 P01_c01.jpg scan_box=354,74,435,160 size=659x700
2026-12-02 13:23:32 UTC  CROP  P04 P04_c01.jpg scan_box=574,420,899,530 size=700x237
2026-12-02 13:23:32 UTC  CROP  P05 P05_c01.jpg scan_box=769,537,992,617 size=700x251
2026-12-02 13:23:32 UTC  CROP  P08 P08_c01.jpg scan_box=480,959,619,1045 size=700x433
2026-12-02 13:23:33 UTC  CROP  P09 P09_c01.jpg scan_box=630,1025,756,1171 size=604x700
2026-12-02 13:23:33 UTC  CROP  P09 P09_c02.jpg scan_box=1408,1096,1633,1168 size=700x224
2026-12-02 13:23:33 UTC  CROP  P10 P10_c01.jpg scan_box=1157,1312,1642,1408 size=700x139
2026-12-02 13:23:33 UTC  CROP  P11 P11_c01.jpg scan_box=857,1513,982,1572 size=700x330
2026-12-02 13:23:33 UTC  CROP  P11 P11_c02.jpg scan_box=660,1652,1045,1732 size=700x145
2026-12-02 13:23:33 UTC  CROP  P11 P11_c03.jpg scan_box=867,1786,956,1845 size=700x464
2026-12-02 13:23:34 UTC  CROP  P11 P11_c04.jpg scan_box=651,1908,1005,1992 size=700x166
2026-12-02 13:24:43 UTC  CROP  P11 P11_c05.jpg scan_box=698,1654,769,1723 size=700x680
2026-12-02 13:25:26 UTC  READINGS  places=7 letters=14 seen_sha256=34aadbf8792701f9992a093a753a2c8dacfaee5ad32c1c3e17fec0bbfb2d16d3
2026-12-02 13:28:45 UTC  APPLY  places=7 changed=2 page_sha256=66eba65462fba1455b2ca348d232576dd57dbff9aad6c25d154080a4903ee5b4 answers_sha256=12912500fd88bf6b205e24efeafa7571215667c791c7177c5f87613f95adaa0a unknown_commands=0
2026-12-02 13:28:45 UTC  DONE  all conditions hold
2026-12-02 13:44:02 UTC  DONE  all conditions hold
```
