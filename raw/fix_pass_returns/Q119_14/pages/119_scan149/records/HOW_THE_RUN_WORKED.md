# How the run worked: Q119_14_119_149

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_14_119_149

Page: cote 119, scan 149. Written by tools/done.py from out/progress.log, 2026-12-02 20:02:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:57:02 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=22
2026-12-02 19:58:09 UTC  CROP  P01 P01_c01.jpg scan_box=534,182,863,355 size=700x368
2026-12-02 19:58:09 UTC  CROP  P02 P02_c01.jpg scan_box=179,362,479,497 size=700x315
2026-12-02 19:58:10 UTC  CROP  P02 P02_c02.jpg scan_box=620,356,792,488 size=700x537
2026-12-02 19:58:10 UTC  CROP  P05 P05_c01.jpg scan_box=241,712,429,815 size=700x384
2026-12-02 19:58:10 UTC  CROP  P06 P06_c01.jpg scan_box=584,706,762,788 size=700x322
2026-12-02 19:58:11 UTC  CROP  P09 P09_c01.jpg scan_box=1148,1003,1272,1064 size=700x344
2026-12-02 19:58:12 UTC  CROP  P10 P10_c01.jpg scan_box=1413,1012,1613,1089 size=700x270
2026-12-02 19:58:12 UTC  CROP  P11 P11_c01.jpg scan_box=1467,1091,1548,1165 size=700x640
2026-12-02 19:58:13 UTC  CROP  P12 P12_c01.jpg scan_box=1113,1149,1477,1260 size=700x213
2026-12-02 19:58:14 UTC  CROP  P13 P13_c01.jpg scan_box=1204,1236,1380,1316 size=700x318
2026-12-02 19:58:14 UTC  CROP  P15 P15_c01.jpg scan_box=91,1571,181,1646 size=700x583
2026-12-02 19:58:15 UTC  CROP  P19 P19_c01.jpg scan_box=1262,1640,1437,1722 size=700x328
2026-12-02 19:59:22 UTC  CROP  P02 P02_c03.jpg scan_box=1146,385,1389,478 size=700x268
2026-12-02 19:59:22 UTC  CROP  P01 P01_c02.jpg scan_box=608,198,700,262 size=700x487
2026-12-02 19:59:53 UTC  READINGS  places=12 letters=23 seen_sha256=156d6a29c96f5375481200aec5d2f45a3b9b7921bf57b5076d1b57157bc998bc
2026-12-02 20:00:56 UTC  CROP  P09 P09_c02.jpg scan_box=506,384,629,471 size=700x495 on=G01
2026-12-02 20:02:04 UTC  APPLY  places=12 changed=5 page_sha256=8a0e429c1fe1e6335e2e22cdd5ec09fa62eb2bb9231cf1d3877ec74c1034b62a answers_sha256=8f05b10bf01c5f55576c0d14d58fc6fd38f7cf27e85d27729ca938afc2a40691 unknown_commands=0
2026-12-02 20:02:05 UTC  DONE  all conditions hold
```
