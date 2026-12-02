# How the run worked: Q160_04_160_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q160_04_160_022

Page: cote 160, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 13:41:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:31:41 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=11
2026-12-02 13:33:06 UTC  CROP  P01 P01_c01.jpg scan_box=260,55,642,249 size=700x355
2026-12-02 13:33:07 UTC  CROP  P02 P02_c01.jpg scan_box=99,103,666,233 size=700x160
2026-12-02 13:33:07 UTC  CROP  P02 P02_c02.jpg scan_box=118,225,497,499 size=700x506
2026-12-02 13:33:08 UTC  CROP  P04 P04_c01.jpg scan_box=818,219,1412,496 size=700x326 on=G01
2026-12-02 13:33:08 UTC  CROP  P05 P05_c01.jpg scan_box=1001,467,1515,634 size=700x227
2026-12-02 13:33:09 UTC  CROP  P05 P05_c02.jpg scan_box=904,724,1594,892 size=700x170
2026-12-02 13:33:09 UTC  CROP  P06 P06_c01.jpg scan_box=232,902,893,1158 size=700x271
2026-12-02 13:33:09 UTC  CROP  P06 P06_c02.jpg scan_box=944,999,1508,1222 size=700x277
2026-12-02 13:33:10 UTC  CROP  P07 P07_c01.jpg scan_box=216,1247,869,1556 size=700x331
2026-12-02 13:33:10 UTC  CROP  P07 P07_c02.jpg scan_box=930,1245,1424,1566 size=700x455
2026-12-02 13:33:10 UTC  CROP  P09 P09_c01.jpg scan_box=633,1685,1128,1930 size=700x346
2026-12-02 13:33:11 UTC  CROP  P10 P10_c01.jpg scan_box=808,1898,1146,1985 size=700x180
2026-12-02 13:33:11 UTC  CROP  P11 P11_c01.jpg scan_box=200,2179,652,2329 size=700x232
2026-12-02 13:33:12 UTC  CROP  P11 P11_c02.jpg scan_box=694,2177,1162,2329 size=700x227
2026-12-02 13:33:12 UTC  CROP  P11 P11_c03.jpg scan_box=1228,2170,1670,2332 size=700x257
2026-12-02 13:33:55 UTC  CROP  P02 P02_c03.jpg scan_box=112,594,562,921 size=700x509 on=G02
2026-12-02 13:34:47 UTC  READINGS  places=9 letters=18 seen_sha256=85dd5a1a62fd6710e56fe6ecf1fd99ee2c04a256e31e5a7d8103d61d5dc6f234
2026-12-02 13:38:18 UTC  APPLY  places=9 changed=6 page_sha256=892585cf06ca9c1518164e4619a212fd310210f74d78b4ef2f81538aaecc4558 answers_sha256=36be07684ece05ea82763ea7548db574ce8be15c583e27b681acdbe2379fd165 unknown_commands=0
2026-12-02 13:38:19 UTC  DONE  all conditions hold
2026-12-02 13:41:34 UTC  DONE  all conditions hold
```
