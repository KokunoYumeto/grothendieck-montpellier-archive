# How the run worked: Q121_13_121_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_13_121_005

Page: cote 121, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 12:15:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:05:36 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=13
2026-12-02 12:07:14 UTC  CROP  P01 P01_c01.jpg scan_box=1070,61,1312,145 size=700x243
2026-12-02 12:07:14 UTC  CROP  P03 P03_c01.jpg scan_box=601,513,715,592 size=700x485
2026-12-02 12:07:14 UTC  CROP  P04 P04_c01.jpg scan_box=975,498,1147,591 size=700x378
2026-12-02 12:07:14 UTC  CROP  P06 P06_c01.jpg scan_box=863,1074,1052,1161 size=700x322
2026-12-02 12:07:14 UTC  CROP  P07 P07_c01.jpg scan_box=894,1293,1034,1375 size=700x410
2026-12-02 12:07:14 UTC  CROP  P08 P08_c01.jpg scan_box=599,1527,836,1612 size=700x251
2026-12-02 12:07:15 UTC  CROP  P08 P08_c02.jpg scan_box=862,1531,1087,1614 size=700x258
2026-12-02 12:07:15 UTC  CROP  P09 P09_c01.jpg scan_box=460,1601,621,1669 size=700x296
2026-12-02 12:07:15 UTC  CROP  P10 P10_c01.jpg scan_box=1090,1636,1174,1715 size=700x658
2026-12-02 12:07:15 UTC  CROP  P11 P11_c01.jpg scan_box=1185,1629,1288,1724 size=700x646
2026-12-02 12:07:15 UTC  CROP  P13 P13_c01.jpg scan_box=737,1801,1418,1900 size=700x102
2026-12-02 12:08:49 UTC  READINGS  places=10 letters=19 seen_sha256=b4639cd6194b9bd873c10ce42e38dde434fc995ceb78061c9dd7e9e525e6d1cd
2026-12-02 12:11:46 UTC  CROP  P11 P11_c02.jpg scan_box=1344,1655,1457,1730 size=700x465
2026-12-02 12:11:46 UTC  CROP  P12 P12_c01.jpg scan_box=1483,1652,1551,1731 size=603x700 on=G05
2026-12-02 12:13:43 UTC  APPLY  places=10 changed=6 page_sha256=6730e28e01c02d7328ee226992a8258bca85eeb8bdcc9e6ebb7eae19196652eb answers_sha256=bb5b4826d8df52aceecddc8a0a997cab9a9c7b83e94524fe7ae963a8c472fbb4 unknown_commands=0
2026-12-02 12:13:44 UTC  DONE  all conditions hold
2026-12-02 12:15:55 UTC  DONE  all conditions hold
```
