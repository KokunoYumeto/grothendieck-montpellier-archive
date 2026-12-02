# How the run worked: Q12s_05_12_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_05_12_081

Page: cote 12, scan 81. Written by tools/done.py from out/progress.log, 2026-12-02 15:56:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:45:34 UTC  PLACES  places=4 pictures=1 his=1 placed_by_map=1
2026-12-02 15:47:56 UTC  CROP  P01 P01_c01.jpg scan_box=544,237,1113,424 size=700x230
2026-12-02 15:47:56 UTC  CROP  P02 P02_c01.jpg scan_box=19,1529,262,1802 size=623x700 on=G01
2026-12-02 15:47:56 UTC  CROP  P03 P03_c01.jpg scan_box=19,1821,289,2077 size=700x664 on=page.jpg
2026-12-02 15:49:45 UTC  READINGS  places=4 letters=5 seen_sha256=4e4ef920779ecfc007c75ebfd485c40648bf524bc0bf751bad06d39fc1c30544
2026-12-02 15:51:01 UTC  CROP  P01 P01_c02.jpg scan_box=518,592,860,643 size=700x104
2026-12-02 15:51:01 UTC  CROP  P01 P01_c03.jpg scan_box=1237,1300,1683,1371 size=700x111
2026-12-02 15:51:01 UTC  CROP  P01 P01_c04.jpg scan_box=283,1940,707,2007 size=700x111
2026-12-02 15:53:26 UTC  CROP  P04 P04_c01.jpg scan_box=22,1825,286,2096 size=682x700 on=page.jpg
2026-12-02 15:54:35 UTC  APPLY-STOPPED  rows P01 and P02 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-02 15:55:59 UTC  APPLY  places=4 changed=3 page_sha256=b5b547d2d4ae1f83d28e669aa8c57003663d6d19c486119c3c91ec08d6e216b0 answers_sha256=98309e7b2e55e9537ed229c045e33180d6e9e79c09766d073529a1a41c0b2778 unknown_commands=1
2026-12-02 15:56:00 UTC  DONE  all conditions hold
```
