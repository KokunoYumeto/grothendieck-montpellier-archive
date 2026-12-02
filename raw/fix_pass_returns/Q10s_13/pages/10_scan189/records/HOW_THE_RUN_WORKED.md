# How the run worked: Q10s_13_10_189

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_13_10_189

Page: cote 10, scan 189. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:54:38 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=6
2026-12-02 15:55:18 UTC  CROP  P01 P01_c01.jpg scan_box=463,61,993,171 size=700x145
2026-12-02 15:55:18 UTC  CROP  P01 P01_c02.jpg scan_box=1039,64,1302,166 size=700x271
2026-12-02 15:55:18 UTC  CROP  P01 P01_c03.jpg scan_box=1433,79,1614,186 size=700x414
2026-12-02 15:55:18 UTC  CROP  P03 P03_c01.jpg scan_box=1225,992,1605,1087 size=700x175
2026-12-02 15:55:18 UTC  CROP  P03 P03_c02.jpg scan_box=650,1000,1095,1093 size=700x146
2026-12-02 15:55:18 UTC  CROP  P03 P03_c03.jpg scan_box=1212,728,1448,924 size=700x581
2026-12-02 15:55:19 UTC  CROP  P04 P04_c01.jpg scan_box=395,1346,625,1431 size=700x259
2026-12-02 15:55:19 UTC  CROP  P05 P05_c01.jpg scan_box=648,1344,860,1418 size=700x244
2026-12-02 15:55:19 UTC  CROP  P06 P06_c01.jpg scan_box=1150,1333,1439,1407 size=700x179
2026-12-02 15:55:49 UTC  READINGS  places=5 letters=7 seen_sha256=74945e846b17ed9cfb43244234a36485cb7314a17ab7c01ad9083d3a81250761
2026-12-02 15:56:40 UTC  APPLY  places=5 changed=4 page_sha256=6a7a3621fa4e1d50ef2054a80b6565d00ef72b377d975d8b79b880ae97446780 answers_sha256=c12eba07f730255f13d77def850fcc92d9b49786b9533c2dec2e3bf3f72bd67d unknown_commands=0
2026-12-02 15:56:40 UTC  DONE  all conditions hold
2026-12-02 16:03:41 UTC  DONE  all conditions hold
```
