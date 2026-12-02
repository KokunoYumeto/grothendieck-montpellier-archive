# How the run worked: Q161x3_07_161-3_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_07_161-3_042

Page: cote 161-3, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:31:20 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=7
2026-12-02 08:32:33 UTC  CROP  P01 P01_c01.jpg scan_box=498,1888,991,1975 size=700x124 on=G06
2026-12-02 08:32:33 UTC  CROP  P01 P01_c02.jpg scan_box=316,1823,903,1905 size=700x98 on=G05
2026-12-02 08:32:33 UTC  CROP  P02 P02_c01.jpg scan_box=1172,1604,1462,1705 size=700x244 on=G05
2026-12-02 08:32:33 UTC  CROP  P03 P03_c01.jpg scan_box=245,1534,382,1637 size=700x526 on=G05
2026-12-02 08:32:34 UTC  CROP  P04 P04_c01.jpg scan_box=1054,1422,1270,1543 size=700x392 on=G05
2026-12-02 08:32:34 UTC  CROP  P04 P04_c02.jpg scan_box=20,1295,156,1378 size=700x427 on=G04
2026-12-02 08:32:34 UTC  CROP  P05 P05_c01.jpg scan_box=417,1051,793,1134 size=700x155 on=G04
2026-12-02 08:32:34 UTC  CROP  P05 P05_c02.jpg scan_box=16,657,289,760 size=700x264 on=G03
2026-12-02 08:32:34 UTC  CROP  P06 P06_c01.jpg scan_box=583,335,1190,405 size=700x81 on=G01
2026-12-02 08:32:35 UTC  CROP  P06 P06_c02.jpg scan_box=954,260,1212,347 size=700x236 on=G01
2026-12-02 08:32:35 UTC  CROP  P07 P07_c01.jpg scan_box=977,126,1146,197 size=700x294 on=G01
2026-12-02 08:33:15 UTC  READINGS  places=7 letters=14 seen_sha256=13720e0c6da87362e41a562bcefb07a17abba694b92be3d7351e431ca17b8f23
2026-12-02 08:36:38 UTC  APPLY  places=7 changed=6 page_sha256=b266ef09ed4742fc08beb6aff6cd790dfbc4b3f000a188e03da2628ae0db8e3b answers_sha256=16baf8d5d881eaa49116f5b52f171bdfbbd2c112314cb85b249a2ab8a2a810aa unknown_commands=0
2026-12-02 08:36:38 UTC  DONE  all conditions hold
2026-12-02 08:55:18 UTC  DONE  all conditions hold
```
