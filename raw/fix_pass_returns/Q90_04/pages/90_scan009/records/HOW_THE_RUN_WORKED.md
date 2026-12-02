# How the run worked: Q90_04_90_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q90_04_90_009

Page: cote 90, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 13:25:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:02:33 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=21
2026-12-02 13:04:23 UTC  CROP  P01 P01_c01.jpg scan_box=386,1835,502,1909 size=700x447 on=G05
2026-12-02 13:04:24 UTC  CROP  P07 P07_c01.jpg scan_box=831,1477,925,1554 size=700x573 on=G05
2026-12-02 13:04:24 UTC  CROP  P09 P09_c01.jpg scan_box=392,1361,472,1423 size=700x542 on=G05
2026-12-02 13:04:25 UTC  CROP  P13 P13_c01.jpg scan_box=961,1247,1057,1309 size=700x452 on=G05
2026-12-02 13:04:25 UTC  CROP  P14 P14_c01.jpg scan_box=389,1069,626,1129 size=700x177
2026-12-02 13:04:26 UTC  CROP  P21 P21_c01.jpg scan_box=775,123,1305,238 size=700x152 on=G01
2026-12-02 13:04:26 UTC  CROP  P21 P21_c02.jpg scan_box=582,30,1230,194 size=700x177 on=page.jpg
2026-12-02 13:04:27 UTC  CROP  P23 P23_c01.jpg scan_box=1329,391,1623,685 size=700x700 on=page.jpg
2026-12-02 13:05:36 UTC  READINGS  places=7 letters=7 seen_sha256=75b10790071a1090aaf221e32267f0ea0866a1b0f29a5e84f2e169b9a0e4c7de
2026-12-02 13:06:44 UTC  CROP  P21 P21_c03.jpg scan_box=93,213,283,301 size=700x324 on=G01
2026-12-02 13:08:56 UTC  APPLY  places=7 changed=2 page_sha256=1749ebe65f4c5fe9cd5b3aee7006e1611f05fe22571ab7b66a2b84be1291a802 answers_sha256=4cd8aae25b2221477fb2354048a43270b318a913717c74d68b93303647b19626 unknown_commands=0
2026-12-02 13:08:56 UTC  DONE  all conditions hold
2026-12-02 13:25:48 UTC  DONE  all conditions hold
```
