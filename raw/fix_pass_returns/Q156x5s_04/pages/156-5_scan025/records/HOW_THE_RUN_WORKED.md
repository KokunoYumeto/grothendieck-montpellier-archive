# How the run worked: Q156x5s_04_156-5_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_04_156-5_025

Page: cote 156-5, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 15:54:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:49:28 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=9
2026-12-02 15:50:36 UTC  CROP  P01 P01_c01.jpg scan_box=951,168,1071,285 size=700x682
2026-12-02 15:50:36 UTC  CROP  P03 P03_c01.jpg scan_box=1157,1200,1251,1295 size=693x700
2026-12-02 15:50:37 UTC  CROP  P04 P04_c01.jpg scan_box=1308,1347,1447,1425 size=700x393
2026-12-02 15:50:37 UTC  CROP  P05 P05_c01.jpg scan_box=636,1571,844,1681 size=700x370
2026-12-02 15:50:37 UTC  CROP  P07 P07_c01.jpg scan_box=580,2025,905,2122 size=700x209
2026-12-02 15:50:37 UTC  CROP  P09 P09_c01.jpg scan_box=525,2241,673,2314 size=700x345
2026-12-02 15:52:01 UTC  READINGS  places=6 letters=6 seen_sha256=1b61bed86f6d177b5b20baed9eac63cd62ae3df528c358c227cd5ccc71ea8f98
2026-12-02 15:53:12 UTC  CROP  X01 X01_c01.jpg scan_box=261,452,471,635 size=700x610 on=G02
2026-12-02 15:53:13 UTC  CROP  X02 X02_c01.jpg scan_box=606,1287,895,1380 size=700x225 on=G03
2026-12-02 15:53:13 UTC  CROP  X03 X03_c01.jpg scan_box=1019,1274,1316,1376 size=700x240 on=G03
2026-12-02 15:54:18 UTC  APPLY  places=6 changed=8 page_sha256=4fe4d401dcbd4113fef33d87b6b007e1cfd0c444306d7b2a434f53b88250d2dc answers_sha256=a03034ce374c841ea0e3d441ae8017435f82bcd87417b7d3e985ff199479cb77 unknown_commands=0
2026-12-02 15:54:18 UTC  DONE  all conditions hold
```
