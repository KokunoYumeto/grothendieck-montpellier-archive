# How the run worked: Q19_12_19_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_12_19_068

Page: cote 19, scan 68. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:20 UTC.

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
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:09:40 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=7
2026-12-02 13:12:24 UTC  CROP  P01 P01_c01.jpg scan_box=1115,1955,1466,2090 size=700x269 on=G04
2026-12-02 13:12:25 UTC  CROP  P02 P02_c01.jpg scan_box=1186,1802,1378,1973 size=700x623 on=G04
2026-12-02 13:12:25 UTC  CROP  P03 P03_c01.jpg scan_box=852,1887,1025,2072 size=655x700 on=G04
2026-12-02 13:12:25 UTC  CROP  P04 P04_c01.jpg scan_box=672,1804,1016,1884 size=700x163 on=G04
2026-12-02 13:12:25 UTC  CROP  P04 P04_c02.jpg scan_box=674,1737,974,1805 size=700x159 on=G04
2026-12-02 13:12:26 UTC  CROP  P04 P04_c03.jpg scan_box=258,1726,558,1900 size=700x406 on=G04
2026-12-02 13:12:26 UTC  CROP  P05 P05_c01.jpg scan_box=1066,1576,1474,1765 size=700x324 on=G03
2026-12-02 13:12:26 UTC  CROP  P06 P06_c01.jpg scan_box=14,1509,555,1607 size=700x127 on=G02
2026-12-02 13:12:26 UTC  CROP  P07 P07_c01.jpg scan_box=1080,1362,1614,1582 size=700x288 on=G02
2026-12-02 13:12:26 UTC  CROP  P07 P07_c02.jpg scan_box=253,1253,561,1382 size=700x293 on=G02
2026-12-02 13:12:26 UTC  CROP  P07 P07_c03.jpg scan_box=75,1115,422,1261 size=700x295 on=G01
2026-12-02 13:14:41 UTC  READINGS  places=7 letters=14 seen_sha256=7981acb42b64e8a3a1787f2df12885f75528a28baffe4617685f2ffdb42afb7b
2026-12-02 13:18:35 UTC  APPLY  places=7 changed=7 page_sha256=168882e7d9a0170196f04d37f79132f56878b17f7616b715237d68bad135ef45 answers_sha256=f3639df1d7471be4c114aab20b8ed4657cffca473cb6fb656915b4f4c9acc86a unknown_commands=0
2026-12-02 13:18:35 UTC  DONE  all conditions hold
2026-12-02 13:27:20 UTC  DONE  all conditions hold
```
