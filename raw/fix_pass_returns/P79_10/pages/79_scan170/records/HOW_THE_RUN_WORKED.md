# How the run worked: P79_10_79_170

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_10_79_170

Page: cote 79, scan 170. Written by tools/done.py from out/progress.log, 2026-12-02 08:19:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:43:51 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=20
2026-12-02 07:58:51 UTC  CROP  P01 P01_c01.jpg scan_box=1393,73,1514,144 size=700x411
2026-12-02 07:58:51 UTC  CROP  P02 P02_c01.jpg scan_box=932,152,990,232 size=508x700
2026-12-02 07:58:52 UTC  CROP  P04 P04_c01.jpg scan_box=305,244,591,422 size=700x436
2026-12-02 07:58:52 UTC  CROP  P04 P04_c02.jpg scan_box=940,219,1537,336 size=700x137
2026-12-02 07:58:52 UTC  CROP  P06 P06_c01.jpg scan_box=791,404,920,480 size=700x412
2026-12-02 07:58:52 UTC  CROP  P07 P07_c01.jpg scan_box=1499,445,1671,537 size=700x374
2026-12-02 07:58:52 UTC  CROP  P08 P08_c01.jpg scan_box=666,584,1045,758 size=700x321
2026-12-02 07:58:52 UTC  CROP  P08 P08_c02.jpg scan_box=666,752,1062,845 size=700x164
2026-12-02 07:58:52 UTC  CROP  P10 P10_c01.jpg scan_box=683,1078,987,1184 size=700x244
2026-12-02 07:58:53 UTC  CROP  P10 P10_c02.jpg scan_box=1075,1051,1405,1162 size=700x235
2026-12-02 07:58:53 UTC  CROP  P11 P11_c01.jpg scan_box=654,1203,1009,1299 size=700x189
2026-12-02 07:58:53 UTC  CROP  P12 P12_c01.jpg scan_box=740,1285,1052,1381 size=700x215
2026-12-02 07:58:53 UTC  CROP  P14 P14_c01.jpg scan_box=725,1471,1150,1555 size=700x138
2026-12-02 07:58:53 UTC  CROP  P18 P18_c01.jpg scan_box=962,1741,1296,1820 size=700x166
2026-12-02 07:58:53 UTC  CROP  P20 P20_c01.jpg scan_box=699,2085,1085,2196 size=700x201
2026-12-02 07:58:53 UTC  CROP  P20 P20_c02.jpg scan_box=658,2173,1178,2286 size=700x152
2026-12-02 07:58:54 UTC  CROP  P20 P20_c03.jpg scan_box=1236,2179,1504,2276 size=700x253
2026-12-02 07:59:52 UTC  READINGS  places=14 letters=28 seen_sha256=be28ae02526fbc1a0eac9a1352b92e78116d35785edd97fd7babe51964549a26
2026-12-02 08:01:21 UTC  CROP  P20 P20_c04.jpg scan_box=845,2153,903,2194 size=700x495
2026-12-02 08:02:39 UTC  APPLY  places=14 changed=3 page_sha256=01708274b030aff30605505e759441aafbca1dc289e9ab7186a51e1c782ad30c answers_sha256=cceaa32a2e8ac0b985828f4ce131c1121a3b622d30b2d4120649a8fcfc0ecde8 unknown_commands=0
2026-12-02 08:02:39 UTC  DONE  all conditions hold
2026-12-02 08:19:17 UTC  DONE  all conditions hold
```
