# How the run worked: Q105_05_105_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_05_105_047

Page: cote 105, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:53 UTC.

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
| a letter | 5 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:01:48 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=17
2026-12-02 12:03:15 UTC  CROP  P01 P01_c01.jpg scan_box=567,14,1168,142 size=700x149
2026-12-02 12:03:15 UTC  CROP  P03 P03_c01.jpg scan_box=613,569,778,661 size=700x390
2026-12-02 12:03:15 UTC  CROP  P04 P04_c01.jpg scan_box=1095,511,1432,602 size=700x189
2026-12-02 12:03:15 UTC  CROP  P06 P06_c01.jpg scan_box=376,1091,660,1200 size=700x269
2026-12-02 12:03:16 UTC  CROP  P07 P07_c01.jpg scan_box=769,1033,1139,1257 size=700x424
2026-12-02 12:03:16 UTC  CROP  P08 P08_c01.jpg scan_box=318,1657,459,1725 size=700x338
2026-12-02 12:03:16 UTC  CROP  P09 P09_c01.jpg scan_box=903,1571,1237,1667 size=700x201
2026-12-02 12:03:16 UTC  CROP  P11 P11_c01.jpg scan_box=796,1635,1133,1713 size=700x162
2026-12-02 12:03:16 UTC  CROP  P12 P12_c01.jpg scan_box=365,1864,544,1925 size=700x239
2026-12-02 12:03:16 UTC  CROP  P14 P14_c01.jpg scan_box=315,1941,553,2015 size=700x218
2026-12-02 12:03:17 UTC  CROP  X01 X01_c01.jpg scan_box=573,395,756,483 size=700x337 on=G02
2026-12-02 12:03:17 UTC  CROP  X02 X02_c01.jpg scan_box=322,1704,437,1795 size=700x554 on=G05
2026-12-02 12:04:36 UTC  READINGS  places=10 letters=20 seen_sha256=736a273f55ce1eae90b18f56a5be6c63a056eb6fc8f689d2737627b18e9aba5a
2026-12-02 12:05:29 UTC  CROP  P04 P04_c02.jpg scan_box=610,642,966,725 size=700x163
2026-12-02 12:06:38 UTC  APPLY  places=10 changed=7 page_sha256=a26cd3998542dff951d97e7d3d68a7e24cd2e124a9366b3eb8bccc9aad44873f answers_sha256=2d3246332ac548f0a720ce775eac3027b080c0551212f9cc365f4d616a00bc92 unknown_commands=0
2026-12-02 12:06:38 UTC  DONE  all conditions hold
2026-12-02 12:07:53 UTC  DONE  all conditions hold
```
