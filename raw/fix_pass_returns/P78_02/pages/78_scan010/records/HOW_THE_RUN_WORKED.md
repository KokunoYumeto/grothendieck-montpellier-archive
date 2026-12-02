# How the run worked: P78_02_78_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_02_78_010

Page: cote 78, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 08:30:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:43:14 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=13
2026-12-02 08:00:03 UTC  CROP  P01 P01_c01.jpg scan_box=1211,2136,1313,2230 size=700x645 on=G05
2026-12-02 08:00:03 UTC  CROP  P01 P01_c02.jpg scan_box=382,2136,537,2226 size=700x406 on=G05
2026-12-02 08:00:03 UTC  CROP  P03 P03_c01.jpg scan_box=192,1831,669,2041 size=700x308 on=G04
2026-12-02 08:00:03 UTC  CROP  P04 P04_c01.jpg scan_box=921,1656,1198,1863 size=700x523 on=G04
2026-12-02 08:00:04 UTC  CROP  P05 P05_c01.jpg scan_box=194,1585,857,1682 size=700x102 on=G04
2026-12-02 08:00:04 UTC  CROP  P06 P06_c01.jpg scan_box=786,1396,1038,1523 size=700x353 on=G03
2026-12-02 08:00:04 UTC  CROP  P07 P07_c01.jpg scan_box=541,1197,1203,1396 size=700x210 on=G04
2026-12-02 08:00:04 UTC  CROP  P08 P08_c01.jpg scan_box=719,744,1121,872 size=700x223 on=G02
2026-12-02 08:00:04 UTC  CROP  P09 P09_c01.jpg scan_box=94,668,362,785 size=700x306 on=G02
2026-12-02 08:00:04 UTC  CROP  P10 P10_c01.jpg scan_box=941,553,1147,636 size=700x282 on=G01
2026-12-02 08:00:04 UTC  CROP  P11 P11_c01.jpg scan_box=829,467,1153,547 size=700x173 on=G01
2026-12-02 08:00:05 UTC  CROP  P12 P12_c01.jpg scan_box=450,474,759,560 size=700x195 on=G01
2026-12-02 08:00:05 UTC  CROP  P13 P13_c01.jpg scan_box=630,305,772,370 size=700x320 on=G01
2026-12-02 08:01:01 UTC  CROP  P07 P07_c02.jpg scan_box=47,1165,690,1393 size=700x248 on=page.jpg
2026-12-02 08:01:01 UTC  CROP  P08 P08_c02.jpg scan_box=841,716,1039,789 size=700x258 on=G02
2026-12-02 08:01:01 UTC  CROP  P12 P12_c02.jpg scan_box=271,403,429,478 size=700x332 on=G01
2026-12-02 08:01:01 UTC  CROP  P13 P13_c02.jpg scan_box=712,207,836,296 size=700x502 on=G01
2026-12-02 08:02:00 UTC  READINGS  places=12 letters=24 seen_sha256=4d008ab5f370460c03332d6fade30c76f27ea6599b80d485be2970dddefe4836
2026-12-02 08:05:00 UTC  APPLY  places=12 changed=8 page_sha256=fbfd56f6c101c3235ebf149bbedd44db8a879669a3396333f1d93d26efc3b6e8 answers_sha256=a0fc9bde98de6a3e087b2ef23c573de7d4e00246b8b0285ebd3c7699ec722308 unknown_commands=0
2026-12-02 08:05:00 UTC  DONE  all conditions hold
2026-12-02 08:30:35 UTC  DONE  all conditions hold
```
