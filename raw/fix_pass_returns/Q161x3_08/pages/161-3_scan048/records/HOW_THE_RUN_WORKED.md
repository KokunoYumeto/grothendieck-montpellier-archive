# How the run worked: Q161x3_08_161-3_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_08_161-3_048

Page: cote 161-3, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 08:59:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:42:09 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=10
2026-12-02 08:43:24 UTC  CROP  P01 P01_c01.jpg scan_box=452,130,658,281 size=700x513
2026-12-02 08:43:24 UTC  CROP  P02 P02_c01.jpg scan_box=1435,188,1670,270 size=700x244
2026-12-02 08:43:24 UTC  CROP  P04 P04_c01.jpg scan_box=529,260,732,348 size=700x303
2026-12-02 08:43:24 UTC  CROP  P05 P05_c01.jpg scan_box=317,525,555,669 size=700x424
2026-12-02 08:43:25 UTC  CROP  P05 P05_c02.jpg scan_box=264,665,982,883 size=700x213
2026-12-02 08:43:25 UTC  CROP  P06 P06_c01.jpg scan_box=604,895,1316,997 size=700x100
2026-12-02 08:43:25 UTC  CROP  P07 P07_c01.jpg scan_box=939,989,1217,1102 size=700x285
2026-12-02 08:43:25 UTC  CROP  P08 P08_c01.jpg scan_box=707,1150,1032,1263 size=700x243
2026-12-02 08:43:25 UTC  CROP  P08 P08_c02.jpg scan_box=1042,1131,1526,1265 size=700x194
2026-12-02 08:43:25 UTC  CROP  P08 P08_c03.jpg scan_box=300,1293,643,1451 size=700x322
2026-12-02 08:43:26 UTC  CROP  P09 P09_c01.jpg scan_box=727,1257,1493,1398 size=700x129
2026-12-02 08:43:26 UTC  CROP  P09 P09_c02.jpg scan_box=437,1435,1089,1626 size=700x205
2026-12-02 08:43:26 UTC  CROP  P10 P10_c01.jpg scan_box=334,1664,832,1785 size=700x170
2026-12-02 08:43:26 UTC  CROP  P10 P10_c02.jpg scan_box=843,1697,1221,1792 size=700x176
2026-12-02 08:44:27 UTC  CROP  P05 P05_c03.jpg scan_box=755,699,869,771 size=700x442
2026-12-02 08:44:27 UTC  CROP  P06 P06_c02.jpg scan_box=1014,930,1150,1000 size=700x360
2026-12-02 08:44:27 UTC  CROP  P09 P09_c03.jpg scan_box=813,1258,1008,1336 size=700x280
2026-12-02 08:45:12 UTC  READINGS  places=10 letters=20 seen_sha256=91e7d017d593d01669477d1df46fdc3a747bfa6edd06f84ff2e8744efa5a38b8
2026-12-02 08:47:13 UTC  APPLY  places=10 changed=2 page_sha256=0e3779395468402c05d55373b748f8e1992ab4dda25b0eba57b6db3bbedd24cf answers_sha256=b60c61e333061f5180e09270c923ecbf63ea3cce96e9b3337325567d89035b24 unknown_commands=0
2026-12-02 08:47:13 UTC  DONE  all conditions hold
2026-12-02 08:59:31 UTC  DONE  all conditions hold
```
