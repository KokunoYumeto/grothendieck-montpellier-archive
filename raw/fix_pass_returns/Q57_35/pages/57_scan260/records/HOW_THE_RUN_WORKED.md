# How the run worked: Q57_35_57_260

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_35_57_260

Page: cote 57, scan 260. Written by tools/done.py from out/progress.log, 2026-12-03 14:45:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| changed, without a close-up | 1 |
| kept, on a close-up | 12 |

Changed without a close-up: X02 (none (G02 x0.84)).

## The log

```
2026-12-03 14:32:21 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=15
2026-12-03 14:33:09 UTC  CROP  P01 P01_c01.jpg scan_box=1301,158,1535,291 size=700x398
2026-12-03 14:33:09 UTC  CROP  P02 P02_c01.jpg scan_box=1407,219,1627,299 size=700x255
2026-12-03 14:33:09 UTC  CROP  P03 P03_c01.jpg scan_box=269,557,435,640 size=700x350
2026-12-03 14:33:09 UTC  CROP  P04 P04_c01.jpg scan_box=885,680,1075,759 size=700x291
2026-12-03 14:33:09 UTC  CROP  P05 P05_c01.jpg scan_box=1278,692,1566,800 size=700x262
2026-12-03 14:33:10 UTC  CROP  P06 P06_c01.jpg scan_box=855,794,1155,898 size=700x243
2026-12-03 14:33:10 UTC  CROP  P07 P07_c01.jpg scan_box=327,895,505,987 size=700x362
2026-12-03 14:33:10 UTC  CROP  P08 P08_c01.jpg scan_box=753,1005,1112,1103 size=700x191
2026-12-03 14:33:10 UTC  CROP  P09 P09_c01.jpg scan_box=520,1200,618,1288 size=700x629
2026-12-03 14:33:10 UTC  CROP  P10 P10_c01.jpg scan_box=695,1202,981,1287 size=700x208
2026-12-03 14:33:10 UTC  CROP  P11 P11_c01.jpg scan_box=1258,1232,1447,1317 size=700x315
2026-12-03 14:33:11 UTC  CROP  P12 P12_c01.jpg scan_box=305,1442,408,1504 size=700x421
2026-12-03 14:33:11 UTC  CROP  P13 P13_c01.jpg scan_box=1160,1427,1521,1531 size=700x202
2026-12-03 14:33:11 UTC  CROP  P14 P14_c01.jpg scan_box=501,1734,869,1823 size=700x169
2026-12-03 14:33:11 UTC  CROP  P15 P15_c01.jpg scan_box=1061,1872,1337,1966 size=700x238
2026-12-03 14:33:58 UTC  CROP  P11 P11_c02.jpg scan_box=990,102,1159,190 size=700x364 on=G01
2026-12-03 14:33:58 UTC  READINGS  places=15 letters=29 seen_sha256=e7033466a0a443394a17257378457f3c39a8736c8b48ea186290c34bcfaacd2b
2026-12-03 14:34:56 UTC  CROP  X01 X01_c01.jpg scan_box=947,480,1190,589 size=700x314 on=G02
2026-12-03 14:35:54 UTC  APPLY-STOPPED  out/extra.tsv, row 2: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 14:35:59 UTC  APPLY  places=15 changed=5 page_sha256=6c7c27952ca49cab57ae3ff2670fb34251060968cc27d6a070c929cbe35527cf answers_sha256=8a09216a2538284043c3121ed6e4ad9e9cee1d667eba2aaa6e75977a7eaace6f unknown_commands=0
2026-12-03 14:35:59 UTC  DONE  all conditions hold
2026-12-03 14:45:52 UTC  DONE  all conditions hold
```
