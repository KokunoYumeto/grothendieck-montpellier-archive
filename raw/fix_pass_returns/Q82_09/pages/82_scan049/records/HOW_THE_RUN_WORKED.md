# How the run worked: Q82_09_82_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_09_82_049

Page: cote 82, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 12:42:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:19:46 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=12
2026-12-02 12:21:49 UTC  CROP  P01 P01_c01.jpg scan_box=571,58,661,126 size=700x529
2026-12-02 12:21:50 UTC  CROP  P02 P02_c01.jpg scan_box=496,142,781,285 size=700x351
2026-12-02 12:21:50 UTC  CROP  P02 P02_c02.jpg scan_box=915,137,1032,214 size=700x461
2026-12-02 12:21:50 UTC  CROP  P03 P03_c01.jpg scan_box=999,252,1581,339 size=700x105
2026-12-02 12:21:50 UTC  CROP  P04 P04_c01.jpg scan_box=512,553,959,764 size=700x330
2026-12-02 12:21:50 UTC  CROP  P04 P04_c02.jpg scan_box=1171,542,1508,726 size=700x382
2026-12-02 12:21:51 UTC  CROP  P05 P05_c01.jpg scan_box=643,848,1064,942 size=700x156
2026-12-02 12:21:51 UTC  CROP  P05 P05_c02.jpg scan_box=631,964,908,1134 size=700x430 on=G03
2026-12-02 12:21:51 UTC  CROP  P05 P05_c03.jpg scan_box=1155,830,1580,928 size=700x161
2026-12-02 12:21:51 UTC  CROP  P06 P06_c01.jpg scan_box=627,1345,1038,1466 size=700x206
2026-12-02 12:21:52 UTC  CROP  P07 P07_c01.jpg scan_box=559,1500,774,1590 size=700x293 on=G04
2026-12-02 12:21:52 UTC  CROP  P08 P08_c01.jpg scan_box=666,1468,774,1509 size=700x266 on=G04
2026-12-02 12:21:52 UTC  CROP  P09 P09_c01.jpg scan_box=268,1610,711,1675 size=700x103
2026-12-02 12:21:53 UTC  CROP  P10 P10_c01.jpg scan_box=278,1657,538,1746 size=700x240
2026-12-02 12:21:53 UTC  CROP  P11 P11_c01.jpg scan_box=626,1730,919,1841 size=700x265
2026-12-02 12:21:53 UTC  CROP  P12 P12_c01.jpg scan_box=1261,2092,1632,2165 size=700x138
2026-12-02 12:21:53 UTC  CROP  P12 P12_c02.jpg scan_box=803,2156,1163,2261 size=700x204
2026-12-02 12:21:54 UTC  CROP  P14 P14_c01.jpg scan_box=40,1790,305,1995 size=700x542
2026-12-02 12:23:41 UTC  READINGS  places=13 letters=26 seen_sha256=ba7c3aab0f719a981b27abef3b18b7b4e3d102ab004df7099f63e8de39695ff9
2026-12-02 12:24:41 UTC  CROP  P06 P06_c02.jpg scan_box=1083,1332,1214,1428 size=700x513 on=G04
2026-12-02 12:24:41 UTC  CROP  P12 P12_c03.jpg scan_box=814,2054,1159,2118 size=700x130
2026-12-02 12:25:31 UTC  APPLY  places=13 changed=6 page_sha256=05a582f3e3e5721e56792afb3c169b19c0e65f85ca436d1d51c666607142b0a4 answers_sha256=be7e3d57d12bdb788b84fe49a192deb9588ebc72e87e4702425b53c484efa8fa unknown_commands=0
2026-12-02 12:25:31 UTC  DONE  all conditions hold
2026-12-02 12:41:07 UTC  APPLY  places=13 changed=6 page_sha256=1a1da0fdd44b45b633aee14870abb8e3ceafe5e565d07dda536856df9a3638cf answers_sha256=e043d2a7f5893546af2b3d1c68aebb30486f28ffbffef9b99448f4fe3a1d4ba1 unknown_commands=0
2026-12-02 12:41:07 UTC  DONE  all conditions hold
2026-12-02 12:42:28 UTC  DONE  all conditions hold
```
