# How the run worked: Q142s_01_142_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_01_142_007

Page: cote 142, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 15:55:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:51:08 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=13
2026-12-02 15:51:59 UTC  CROP  P01 P01_c01.jpg scan_box=287,273,427,340 size=700x335
2026-12-02 15:51:59 UTC  CROP  P02 P02_c01.jpg scan_box=886,348,990,417 size=700x464
2026-12-02 15:51:59 UTC  CROP  P03 P03_c01.jpg scan_box=290,455,520,524 size=700x210
2026-12-02 15:51:59 UTC  CROP  P04 P04_c01.jpg scan_box=1349,436,1476,514 size=700x430
2026-12-02 15:52:00 UTC  CROP  P05 P05_c01.jpg scan_box=498,770,606,837 size=700x434
2026-12-02 15:52:00 UTC  CROP  P06 P06_c01.jpg scan_box=1018,960,1236,1028 size=700x218
2026-12-02 15:52:00 UTC  CROP  P09 P09_c01.jpg scan_box=408,1846,526,1955 size=700x647
2026-12-02 15:52:00 UTC  CROP  P13 P13_c01.jpg scan_box=962,2074,1198,2168 size=700x279
2026-12-02 15:52:00 UTC  CROP  P15 P15_c01.jpg scan_box=19,2249,124,2345 size=700x640
2026-12-02 15:53:14 UTC  READINGS  places=9 letters=16 seen_sha256=408874444d216eac66e5c2fa66ee7d43bea388cc42b5efb0caff78b3c192f485
2026-12-02 15:53:42 UTC  CROP  P03 P03_c02.jpg scan_box=327,456,410,514 size=700x489
2026-12-02 15:53:42 UTC  CROP  X01 X01_c01.jpg scan_box=1444,243,1653,328 size=700x285 on=G01
2026-12-02 15:55:54 UTC  APPLY  places=9 changed=2 page_sha256=0347c1e278414b35d671f15f16c04a007084f0e3761ba8d0d818843748270b28 answers_sha256=bc46ab3ede6d2357eb74c9a455c382401fc014899594c82bbc2467b6f9ce7d03 unknown_commands=0
2026-12-02 15:55:54 UTC  DONE  all conditions hold
```
