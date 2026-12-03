# How the run worked: Q157x2_19_157-2_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_19_157-2_096

Page: cote 157-2, scan 96. Written by tools/done.py from out/progress.log, 2026-12-03 16:27:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:07:38 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=12
2026-12-03 16:09:09 UTC  CROP  P03 P03_c01.jpg scan_box=1566,237,1624,286 size=700x591
2026-12-03 16:09:09 UTC  CROP  P04 P04_c01.jpg scan_box=701,309,1048,436 size=700x256
2026-12-03 16:09:09 UTC  CROP  P04 P04_c02.jpg scan_box=1554,326,1664,468 size=542x700
2026-12-03 16:09:09 UTC  CROP  P04 P04_c03.jpg scan_box=1423,471,1539,553 size=700x495
2026-12-03 16:09:09 UTC  CROP  P06 P06_c01.jpg scan_box=1322,782,1433,886 size=700x656
2026-12-03 16:09:10 UTC  CROP  P07 P07_c01.jpg scan_box=454,916,597,1022 size=700x519
2026-12-03 16:09:10 UTC  CROP  P08 P08_c01.jpg scan_box=652,1008,1016,1113 size=700x202
2026-12-03 16:09:10 UTC  CROP  P09 P09_c01.jpg scan_box=1340,1000,1468,1071 size=700x388
2026-12-03 16:09:10 UTC  CROP  P12 P12_c01.jpg scan_box=1117,1493,1307,1617 size=700x457
2026-12-03 16:10:30 UTC  READINGS  places=7 letters=7 seen_sha256=c0ea9f0878fc83edc13687f2d4f1b03ddd6876b7567f66cf3abbd300a3044e68
2026-12-03 16:12:55 UTC  APPLY  places=7 changed=5 page_sha256=cf1250aeb257d5eb65cd42bc2ccd4e3f4b0cb3e6d0d92a045d1c018d77b96103 answers_sha256=2ae7436187be1da39d32c9e63babdd835a3a0df9c823fac6d2e9832dadb0dd45 unknown_commands=0
2026-12-03 16:12:55 UTC  DONE  all conditions hold
2026-12-03 16:27:25 UTC  APPLY  places=7 changed=5 page_sha256=cf1250aeb257d5eb65cd42bc2ccd4e3f4b0cb3e6d0d92a045d1c018d77b96103 answers_sha256=6eaee562bfc85f0a1293dd86d1fd2cfb70bcbb03ec348d930b91d3c87d2e4abc unknown_commands=0
2026-12-03 16:27:26 UTC  DONE  all conditions hold
```
