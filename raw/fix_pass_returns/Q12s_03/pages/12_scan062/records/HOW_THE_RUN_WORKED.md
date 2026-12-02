# How the run worked: Q12s_03_12_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_03_12_062

Page: cote 12, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 16:31:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:25:38 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=12
2026-12-02 16:26:14 UTC  CROP  P02 P02_c01.jpg scan_box=496,470,722,559 size=700x276
2026-12-02 16:26:14 UTC  CROP  P02 P02_c02.jpg scan_box=902,470,1372,607 size=700x204
2026-12-02 16:26:14 UTC  CROP  P05 P05_c01.jpg scan_box=919,979,1100,1098 size=700x460
2026-12-02 16:26:15 UTC  CROP  P06 P06_c01.jpg scan_box=238,1140,311,1244 size=491x700
2026-12-02 16:26:15 UTC  CROP  P07 P07_c01.jpg scan_box=256,1283,517,1359 size=700x204
2026-12-02 16:26:16 UTC  CROP  P09 P09_c01.jpg scan_box=1527,1343,1634,1487 size=520x700
2026-12-02 16:26:16 UTC  CROP  P10 P10_c01.jpg scan_box=475,1603,826,1690 size=700x174
2026-12-02 16:26:16 UTC  CROP  P10 P10_c02.jpg scan_box=881,1593,1339,1692 size=700x151
2026-12-02 16:26:17 UTC  CROP  P12 P12_c01.jpg scan_box=283,1937,635,2042 size=700x209
2026-12-02 16:27:19 UTC  READINGS  places=7 letters=8 seen_sha256=62c7fab9ad721cc93480c0c4162416e91a1a5258ab3734bd83aebbab4355c34a
2026-12-02 16:30:43 UTC  APPLY  places=7 changed=3 page_sha256=4c17d736591d5ec1d3d080fc45f9f8c08ef4f584cab9d24ee8b8329a523a38c7 answers_sha256=b60dbb8b14cf5921e70b56eee2e14d30735b04c14a93be2434cba7d0570ac361 unknown_commands=0
2026-12-02 16:30:43 UTC  DONE  all conditions hold
2026-12-02 16:31:55 UTC  DONE  all conditions hold
```
