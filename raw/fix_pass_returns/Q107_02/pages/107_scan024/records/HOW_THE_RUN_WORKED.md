# How the run worked: Q107_02_107_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q107_02_107_024

Page: cote 107, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 13:03:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |

| decided by | places |
|---|---|
| PAGE | 1 |
| PLAIN | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:51:08 UTC  PLACES  places=8 pictures=2 his=0 placed_by_map=8
2026-12-02 12:52:56 UTC  CROP  P01 P01_c01.jpg scan_box=72,846,291,1278 size=355x700 on=page.jpg
2026-12-02 12:52:56 UTC  CROP  P01 P01_c02.jpg scan_box=244,841,525,1278 size=450x700 on=page.jpg
2026-12-02 12:52:56 UTC  CROP  P02 P02_c01.jpg scan_box=561,903,864,1371 size=453x700 on=page.jpg
2026-12-02 12:52:56 UTC  CROP  P02 P02_c02.jpg scan_box=795,919,1046,1325 size=433x700 on=page.jpg
2026-12-02 12:52:57 UTC  CROP  P03 P03_c01.jpg scan_box=492,1752,536,1956 size=151x700 on=G02
2026-12-02 12:52:57 UTC  CROP  P04 P04_c01.jpg scan_box=788,2149,835,2368 size=150x700 on=G02
2026-12-02 12:52:57 UTC  CROP  P05 P05_c01.jpg scan_box=830,2216,868,2366 size=177x700 on=G02
2026-12-02 12:52:58 UTC  CROP  P06 P06_c01.jpg scan_box=943,2251,1398,2411 size=700x246 on=G02
2026-12-02 12:52:58 UTC  CROP  P07 P07_c01.jpg scan_box=1222,2228,1262,2417 size=148x700 on=G02
2026-12-02 12:52:58 UTC  CROP  P08 P08_c01.jpg scan_box=1534,1449,1613,1787 size=164x700 on=page.jpg
2026-12-02 12:53:36 UTC  CROP  P01 P01_c03.jpg scan_box=72,935,156,1070 size=436x700 on=page.jpg
2026-12-02 12:54:10 UTC  READINGS  places=8 letters=16 seen_sha256=8cd379605a1ce6b9edd3cc373040a14c375e57bec8dd07755525a6758b4a853a
2026-12-02 12:54:56 UTC  CROP  P01 P01_c04.jpg scan_box=436,950,525,1065 size=542x700 on=page.jpg
2026-12-02 12:56:53 UTC  APPLY  places=8 changed=3 page_sha256=9c5c19679f1b3e8b534f86e8e4c8532167c893106614c13cd0c64022ebeed962 answers_sha256=eba9eaa3464fb84a98ebd19a22290db632bd85a2df30a2422de8f2e6b43c8ff2 unknown_commands=0
2026-12-02 12:56:53 UTC  DONE  all conditions hold
2026-12-02 13:03:16 UTC  DONE  all conditions hold
```
