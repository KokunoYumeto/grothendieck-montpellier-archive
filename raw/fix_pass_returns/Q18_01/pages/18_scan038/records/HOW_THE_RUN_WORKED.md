# How the run worked: Q18_01_18_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_01_18_038

Page: cote 18, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 09:39:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:08:29 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=10
2026-12-02 09:09:00 UTC  CROP  P01 P01_c01.jpg scan_box=563,124,968,205 size=700x140
2026-12-02 09:09:00 UTC  CROP  P02 P02_c01.jpg scan_box=417,293,683,374 size=700x213
2026-12-02 09:09:00 UTC  CROP  P03 P03_c01.jpg scan_box=532,470,781,536 size=700x186
2026-12-02 09:09:00 UTC  CROP  P04 P04_c01.jpg scan_box=752,540,855,619 size=700x537
2026-12-02 09:09:00 UTC  CROP  P05 P05_c01.jpg scan_box=1417,709,1669,781 size=700x200
2026-12-02 09:09:00 UTC  CROP  P06 P06_c01.jpg scan_box=260,833,622,908 size=700x145
2026-12-02 09:09:01 UTC  CROP  P10 P10_c01.jpg scan_box=482,1216,1100,1462 size=700x279
2026-12-02 09:09:01 UTC  CROP  P10 P10_c02.jpg scan_box=541,1574,1153,1671 size=700x111
2026-12-02 09:09:01 UTC  CROP  P10 P10_c03.jpg scan_box=281,1810,705,1905 size=700x157
2026-12-02 09:09:01 UTC  CROP  P10 P10_c04.jpg scan_box=1061,1709,1630,1878 size=700x208
2026-12-02 09:09:01 UTC  CROP  P10 P10_c05.jpg scan_box=635,1873,1272,2010 size=700x151
2026-12-02 09:09:40 UTC  READINGS  places=8 letters=15 seen_sha256=632bfa5ad51177a3ba41dd2fc289f9ff047abca3fb86dd557f7213dfe6317e1e
2026-12-02 09:10:32 UTC  APPLY  places=8 changed=2 page_sha256=90c7af2e33428db805d895114fd2c412110cdef0fb6a1289b791aa4dcab706cc answers_sha256=81c717088485a2bd0ad506706298dc26268cdd98b40a042d532e098784b5d8bb unknown_commands=0
2026-12-02 09:10:32 UTC  DONE  all conditions hold
2026-12-02 09:39:21 UTC  DONE  all conditions hold
```
