# How the run worked: Q23_10_23_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_10_23_077

Page: cote 23, scan 77. Written by tools/done.py from out/progress.log, 2026-12-02 12:21:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:58:16 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=10
2026-12-02 12:00:18 UTC  CROP  P01 P01_c01.jpg scan_box=113,133,609,233 size=700x141
2026-12-02 12:00:18 UTC  CROP  P01 P01_c02.jpg scan_box=539,13,737,91 size=700x276
2026-12-02 12:00:19 UTC  CROP  P01 P01_c03.jpg scan_box=16,284,488,388 size=700x154
2026-12-02 12:00:19 UTC  CROP  P02 P02_c01.jpg scan_box=158,513,488,631 size=700x250
2026-12-02 12:00:19 UTC  CROP  P03 P03_c01.jpg scan_box=1183,642,1372,736 size=700x348
2026-12-02 12:00:19 UTC  CROP  P04 P04_c01.jpg scan_box=247,819,512,1224 size=458x700 on=G02
2026-12-02 12:00:20 UTC  CROP  P05 P05_c01.jpg scan_box=1025,1015,1573,1260 size=700x313
2026-12-02 12:00:20 UTC  CROP  P05 P05_c02.jpg scan_box=1152,1292,1608,1414 size=700x187
2026-12-02 12:00:20 UTC  CROP  P06 P06_c01.jpg scan_box=640,1604,1108,1731 size=700x190
2026-12-02 12:00:20 UTC  CROP  P06 P06_c02.jpg scan_box=1124,1593,1453,1729 size=700x289
2026-12-02 12:00:20 UTC  CROP  P07 P07_c01.jpg scan_box=1071,1745,1232,1827 size=700x357
2026-12-02 12:00:20 UTC  CROP  P08 P08_c01.jpg scan_box=1330,1800,1445,1873 size=700x444
2026-12-02 12:00:21 UTC  CROP  P09 P09_c01.jpg scan_box=732,1920,992,1994 size=700x199
2026-12-02 12:00:21 UTC  CROP  P10 P10_c01.jpg scan_box=1267,1867,1449,1950 size=700x319
2026-12-02 12:01:54 UTC  READINGS  places=10 letters=20 seen_sha256=b0d7a15ff044cd5824a41e67db4b3a466711495129321a47ce386f210e8f295e
2026-12-02 12:03:17 UTC  CROP  P05 P05_c03.jpg scan_box=656,1293,877,1377 size=700x266
2026-12-02 12:04:23 UTC  APPLY  places=10 changed=7 page_sha256=110a7231ffec2a1172580b3fca939f3513f7c9c7812b79a863f7f1dfedc389f6 answers_sha256=56f3d0a25c0073104876b8cef217b58246f7b9333e616b4f2b236b23db641853 unknown_commands=4
2026-12-02 12:04:23 UTC  DONE  all conditions hold
2026-12-02 12:04:47 UTC  APPLY  places=10 changed=7 page_sha256=1c808f7a1312a472c4b6de5171e149550ec96bd82696afeea9f556283d680047 answers_sha256=d08812f732f9edb73a2d8fa0d3b787885b085cf3b9a9bd3f1b2f738ab1b5b4b5 unknown_commands=0
2026-12-02 12:04:48 UTC  DONE  all conditions hold
2026-12-02 12:17:26 UTC  DONE  all conditions hold
2026-12-02 12:21:50 UTC  DONE  all conditions hold
```
