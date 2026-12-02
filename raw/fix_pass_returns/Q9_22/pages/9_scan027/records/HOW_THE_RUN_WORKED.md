# How the run worked: Q9_22_9_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_22_9_027

Page: cote 9, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 13:20:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:43:25 UTC  PLACES  places=14 pictures=7 his=0 placed_by_map=19
2026-12-02 12:45:36 UTC  CROP  P01 P01_c01.jpg scan_box=372,147,583,245 size=700x325
2026-12-02 12:45:36 UTC  CROP  P02 P02_c01.jpg scan_box=856,152,1086,234 size=700x250
2026-12-02 12:45:36 UTC  CROP  P03 P03_c01.jpg scan_box=1166,158,1419,249 size=700x252
2026-12-02 12:45:36 UTC  CROP  P03 P03_c02.jpg scan_box=1473,165,1652,253 size=700x344
2026-12-02 12:45:36 UTC  CROP  P04 P04_c01.jpg scan_box=457,270,751,337 size=700x160
2026-12-02 12:45:37 UTC  CROP  P06 P06_c01.jpg scan_box=322,576,631,663 size=700x197
2026-12-02 12:45:37 UTC  CROP  P08 P08_c01.jpg scan_box=1402,673,1618,785 size=700x363
2026-12-02 12:45:37 UTC  CROP  P09 P09_c01.jpg scan_box=229,1042,342,1104 size=700x384
2026-12-02 12:45:37 UTC  CROP  P10 P10_c01.jpg scan_box=636,1039,862,1104 size=700x201
2026-12-02 12:45:37 UTC  CROP  P11 P11_c01.jpg scan_box=435,1375,582,1456 size=700x386
2026-12-02 12:45:38 UTC  CROP  P12 P12_c01.jpg scan_box=1127,1349,1283,1423 size=700x332
2026-12-02 12:45:38 UTC  CROP  P12 P12_c02.jpg scan_box=1402,1336,1664,1421 size=700x227
2026-12-02 12:45:38 UTC  CROP  P14 P14_c01.jpg scan_box=991,1584,1147,1663 size=700x354
2026-12-02 12:45:38 UTC  CROP  P17 P17_c01.jpg scan_box=379,1822,781,2022 size=700x348
2026-12-02 12:45:38 UTC  CROP  P18 P18_c01.jpg scan_box=846,1903,1124,2017 size=700x287
2026-12-02 12:45:39 UTC  CROP  P18 P18_c02.jpg scan_box=1139,1888,1390,2044 size=700x435
2026-12-02 12:45:39 UTC  CROP  P19 P19_c01.jpg scan_box=287,2028,579,2119 size=700x218
2026-12-02 12:47:27 UTC  READINGS  places=14 letters=25 seen_sha256=5ca0c844e945a008c03def17f16d3b963452509035afb815bff487ac5ebc53a6
2026-12-02 12:54:01 UTC  APPLY  places=14 changed=8 page_sha256=078f7b7504bb4864a48bfe1e00f8147c8d20ae1c44cb3966cbd4ad567b24eca9 answers_sha256=4d4efd813cdfc1512c2638f9584c13144d3050608f53b77bf2d2172ec27cdb0f unknown_commands=0
2026-12-02 12:54:01 UTC  DONE  all conditions hold
2026-12-02 13:20:28 UTC  DONE  all conditions hold
```
