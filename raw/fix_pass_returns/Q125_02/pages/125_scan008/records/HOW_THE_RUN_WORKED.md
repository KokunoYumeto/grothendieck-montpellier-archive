# How the run worked: Q125_02_125_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q125_02_125_008

Page: cote 125, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:59:16 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=13
2026-12-02 13:01:42 UTC  CROP  P01 P01_c01.jpg scan_box=263,107,392,201 size=700x510
2026-12-02 13:01:42 UTC  CROP  P01 P01_c02.jpg scan_box=485,120,660,212 size=700x368
2026-12-02 13:01:42 UTC  CROP  P01 P01_c03.jpg scan_box=288,349,486,510 size=700x569
2026-12-02 13:01:42 UTC  CROP  P02 P02_c01.jpg scan_box=402,541,598,641 size=700x357
2026-12-02 13:01:42 UTC  CROP  P02 P02_c02.jpg scan_box=557,649,1017,762 size=700x172
2026-12-02 13:01:42 UTC  CROP  P02 P02_c03.jpg scan_box=831,876,1299,993 size=700x175
2026-12-02 13:01:43 UTC  CROP  P02 P02_c04.jpg scan_box=1205,552,1727,849 size=700x398
2026-12-02 13:01:43 UTC  CROP  P05 P05_c01.jpg scan_box=1250,1623,1710,1745 size=700x186
2026-12-02 13:01:43 UTC  CROP  P07 P07_c01.jpg scan_box=1375,1503,1718,1598 size=700x194
2026-12-02 13:01:43 UTC  CROP  P10 P10_c01.jpg scan_box=1258,1982,1381,2056 size=700x421
2026-12-02 13:01:44 UTC  CROP  P12 P12_c01.jpg scan_box=708,2125,796,2197 size=700x573
2026-12-02 13:01:44 UTC  CROP  P15 P15_c01.jpg scan_box=0,2144,102,2223 size=700x542
2026-12-02 13:03:30 UTC  CROP  P01 P01_c04.jpg scan_box=276,232,451,312 size=700x320
2026-12-02 13:03:31 UTC  CROP  P10 P10_c02.jpg scan_box=1258,1982,1425,2056 size=700x310
2026-12-02 13:05:22 UTC  READINGS  places=12 letters=24 seen_sha256=3c9112b3b77ba6cb12234f4ba1e26654d2ec5e98a5fe57fdd9a33b0750f9d5e3
2026-12-02 13:07:32 UTC  CROP  P05 P05_c02.jpg scan_box=774,1660,1255,1755 size=700x138
2026-12-02 13:13:54 UTC  APPLY  places=12 changed=6 page_sha256=5dded8974283dafa861801f72c5a38c5b61ac50e866ae0a5b0bb9c1c47963619 answers_sha256=6cdff308f9944d1648b67c6dd5cc5848397f5eb671a8e9596bbe72d0f1380ced unknown_commands=0
2026-12-02 13:13:54 UTC  DONE  all conditions hold
2026-12-02 13:23:22 UTC  DONE  all conditions hold
```
