# How the run worked: Q31_13_31_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_13_31_012

Page: cote 31, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 12:58:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:14:42 UTC  PLACES  places=6 pictures=1 his=0 placed_by_map=2
2026-12-02 12:15:52 UTC  CROP  P01 P01_c01.jpg scan_box=1191,2017,1613,2085 size=700x113
2026-12-02 12:15:52 UTC  CROP  P02 P02_c01.jpg scan_box=1202,2077,1628,2155 size=700x128
2026-12-02 12:15:52 UTC  CROP  P03 P03_c01.jpg scan_box=37,2034,221,2144 size=700x418 on=G01
2026-12-02 12:15:52 UTC  CROP  P04 P04_c01.jpg scan_box=248,2055,909,2153 size=700x104 on=G01
2026-12-02 12:15:53 UTC  CROP  P05 P05_c01.jpg scan_box=896,2070,1217,2153 size=700x181 on=G01
2026-12-02 12:15:53 UTC  CROP  P06 P06_c01.jpg scan_box=1580,0,1683,88 size=700x598
2026-12-02 12:16:20 UTC  CROP  P01 P01_c02.jpg scan_box=849,1834,1377,1929 size=700x126
2026-12-02 12:16:21 UTC  CROP  P02 P02_c02.jpg scan_box=310,2093,612,2153 size=700x139
2026-12-02 12:17:27 UTC  READINGS  places=6 letters=8 seen_sha256=665091feaea539ac31a286b9f64497e5ad2e23906e762cbb159952a317b985ac
2026-12-02 12:19:10 UTC  CROP-REFUSED  P03 used=8 cap=8
2026-12-02 12:21:28 UTC  APPLY  places=6 changed=3 page_sha256=0822f5497d8472499f017a076a4baadad83c65cf7ac55b0e59ac74a41084f36a answers_sha256=bd1f042a06da9a490d6c1fac4a8414cf9e8a01169bec89398fcc5ecf26fb6fa9 unknown_commands=0
2026-12-02 12:21:28 UTC  DONE  all conditions hold
2026-12-02 12:56:55 UTC  APPLY  places=6 changed=5 page_sha256=1baf95dc20dccbf18a93b19e2914d75afa032db90c84eb2bc2175bc28fc9e582 answers_sha256=33ba7c01b27b2bbc83f1ec62ddb186340307731f161f74241f5c7b4c86615710 unknown_commands=0
2026-12-02 12:56:55 UTC  DONE  all conditions hold
2026-12-02 12:58:10 UTC  DONE  all conditions hold
```
