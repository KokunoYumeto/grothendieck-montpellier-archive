# How the run worked: Q157x5_59_157-5_297

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_59_157-5_297

Page: cote 157-5, scan 297. Written by tools/done.py from out/progress.log, 2026-12-03 18:49:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:35:35 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=21
2026-12-03 18:36:08 UTC  CROP  P04 P04_c01.jpg scan_box=831,562,1525,689 size=700x128
2026-12-03 18:36:08 UTC  CROP  P05 P05_c01.jpg scan_box=213,690,527,771 size=700x181
2026-12-03 18:36:08 UTC  CROP  P07 P07_c01.jpg scan_box=1187,956,1332,1031 size=700x362
2026-12-03 18:36:08 UTC  CROP  P11 P11_c01.jpg scan_box=655,1180,1252,1247 size=700x79
2026-12-03 18:36:09 UTC  CROP  P21 P21_c01.jpg scan_box=820,2084,1137,2187 size=700x227
2026-12-03 18:36:09 UTC  CROP  P22 P22_c01.jpg scan_box=27,379,324,875 size=419x700 on=G01
2026-12-03 18:37:07 UTC  CROP  P04 P04_c02.jpg scan_box=1092,526,1388,659 size=700x315
2026-12-03 18:37:07 UTC  CROP  P22 P22_c02.jpg scan_box=11,139,164,360 size=485x700 on=page.jpg
2026-12-03 18:37:24 UTC  READINGS  places=6 letters=6 seen_sha256=25bef4d22cc731769704e831aefbe1f93b6948cd2a85d9dbf610a243ce8bc2ec
2026-12-03 18:39:36 UTC  APPLY  places=6 changed=4 page_sha256=68f0a00401e0f62f774ea1c3f7bbb504af1b0c1005729da9efa15bb0d6a5bf04 answers_sha256=c62d9561a1fe69e96c5b0d65dacf917ba40f6202d90fb130c8adc23dba4010a9 unknown_commands=0
2026-12-03 18:39:36 UTC  DONE  all conditions hold
2026-12-03 18:49:19 UTC  DONE  all conditions hold
```
