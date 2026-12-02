# How the run worked: Q93_35_93_228

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_35_93_228

Page: cote 93, scan 228. Written by tools/done.py from out/progress.log, 2026-12-02 19:15:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 18:56:29 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=15
2026-12-02 18:57:55 UTC  CROP  P01 P01_c01.jpg scan_box=438,91,598,171 size=700x350
2026-12-02 18:57:55 UTC  CROP  P02 P02_c01.jpg scan_box=1171,115,1355,189 size=700x282
2026-12-02 18:57:56 UTC  CROP  P05 P05_c01.jpg scan_box=615,273,773,336 size=700x279
2026-12-02 18:57:57 UTC  CROP  P06 P06_c01.jpg scan_box=999,581,1169,666 size=700x350
2026-12-02 18:57:57 UTC  CROP  P08 P08_c01.jpg scan_box=224,905,326,990 size=700x583
2026-12-02 18:57:58 UTC  CROP  P08 P08_c02.jpg scan_box=1049,899,1175,989 size=700x500
2026-12-02 18:57:58 UTC  CROP  P09 P09_c01.jpg scan_box=354,1175,460,1276 size=700x667
2026-12-02 18:57:59 UTC  CROP  P10 P10_c01.jpg scan_box=776,1148,868,1241 size=692x700
2026-12-02 18:58:00 UTC  CROP  P12 P12_c01.jpg scan_box=1369,1393,1632,1515 size=700x325
2026-12-02 18:58:01 UTC  CROP  P13 P13_c01.jpg scan_box=1160,1562,1325,1669 size=700x454
2026-12-02 18:58:02 UTC  CROP  P14 P14_c01.jpg scan_box=300,1816,424,1912 size=700x542
2026-12-02 18:58:03 UTC  CROP  P15 P15_c01.jpg scan_box=805,1970,916,2057 size=700x549
2026-12-02 18:58:59 UTC  READINGS  places=11 letters=22 seen_sha256=708d59a271b7026d010aadf95ceacbcab1e0bc3d3dff4f8bb5a06761c720078e
2026-12-02 19:00:12 UTC  CROP  X01 X01_c01.jpg scan_box=1050,647,1164,735 size=700x540 on=G02
2026-12-02 19:02:07 UTC  APPLY  places=11 changed=4 page_sha256=7ec5501b80ce646b5e59ccd3d05cc1bef236405a38a211805d42e2c2f7cb3f38 answers_sha256=b483870087906af8788e4dc4f9897c68df0ca8d9c96a5cfaddcc3ef08ec1053e unknown_commands=0
2026-12-02 19:02:07 UTC  DONE  all conditions hold
2026-12-02 19:15:10 UTC  DONE  all conditions hold
```
