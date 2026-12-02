# How the run worked: Q10s_05_10_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_05_10_063

Page: cote 10, scan 63. Written by tools/done.py from out/progress.log, 2026-12-02 15:50:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:45:09 UTC  PLACES  places=12 pictures=7 his=1 placed_by_map=42
2026-12-02 15:45:42 UTC  CROP  P01 P01_c01.jpg scan_box=598,139,723,195 size=700x314
2026-12-02 15:45:42 UTC  CROP  P04 P04_c01.jpg scan_box=1115,213,1211,283 size=700x510
2026-12-02 15:45:42 UTC  CROP  P08 P08_c01.jpg scan_box=889,349,1010,412 size=700x364
2026-12-02 15:45:43 UTC  CROP  P11 P11_c01.jpg scan_box=1468,430,1606,494 size=700x325
2026-12-02 15:45:43 UTC  CROP  P12 P12_c01.jpg scan_box=540,499,640,558 size=700x413
2026-12-02 15:45:43 UTC  CROP  P19 P19_c01.jpg scan_box=771,695,877,779 size=700x555
2026-12-02 15:45:43 UTC  CROP  P28 P28_c01.jpg scan_box=648,1064,849,1129 size=700x226
2026-12-02 15:45:43 UTC  CROP  P31 P31_c01.jpg scan_box=1209,1133,1309,1187 size=700x378
2026-12-02 15:45:44 UTC  CROP  P37 P37_c01.jpg scan_box=384,1634,453,1703 size=700x700
2026-12-02 15:45:44 UTC  CROP  P38 P38_c01.jpg scan_box=998,1594,1110,1708 size=688x700
2026-12-02 15:45:44 UTC  CROP  P40 P40_c01.jpg scan_box=1268,1771,1460,1858 size=700x317
2026-12-02 15:45:44 UTC  CROP  P42 P42_c01.jpg scan_box=1097,2022,1265,2107 size=700x354
2026-12-02 15:46:46 UTC  CROP  P21 P21_c01.jpg scan_box=667,849,1028,913 size=700x124
2026-12-02 15:46:46 UTC  CROP  P43 P43_c01.jpg scan_box=11,1497,821,1893 size=700x342 on=page.jpg
2026-12-02 15:47:16 UTC  READINGS  places=12 letters=14 seen_sha256=e7a4f30adf7373daca59739ce5db69ed1add248355e8d33e3e848485e9bdfb0a
2026-12-02 15:48:58 UTC  CROP  P23 P23_c01.jpg scan_box=1209,925,1597,979 size=700x97
2026-12-02 15:50:10 UTC  APPLY  places=12 changed=8 page_sha256=697d525af920adac2f42849382fb2b17a4c2dada0ba431154725b8b87c681f73 answers_sha256=31a0e74f7678172a066f3d6e0b7b23375b920918ce3befdb0a5262e5c6bca097 unknown_commands=0
2026-12-02 15:50:11 UTC  DONE  all conditions hold
```
