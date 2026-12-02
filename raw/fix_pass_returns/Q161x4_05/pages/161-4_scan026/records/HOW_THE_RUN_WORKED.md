# How the run worked: Q161x4_05_161-4_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_05_161-4_026

Page: cote 161-4, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:15:22 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=10
2026-12-02 09:16:03 UTC  CROP  P01 P01_c01.jpg scan_box=213,271,478,365 size=700x248
2026-12-02 09:16:04 UTC  CROP  P01 P01_c02.jpg scan_box=719,36,906,262 size=579x700
2026-12-02 09:16:04 UTC  CROP  P02 P02_c01.jpg scan_box=305,631,392,738 size=569x700
2026-12-02 09:16:04 UTC  CROP  P03 P03_c01.jpg scan_box=408,620,548,719 size=700x495
2026-12-02 09:16:04 UTC  CROP  P04 P04_c01.jpg scan_box=299,665,393,898 size=282x700 on=G02
2026-12-02 09:16:04 UTC  CROP  P05 P05_c01.jpg scan_box=780,541,1310,732 size=700x252
2026-12-02 09:16:04 UTC  CROP  P06 P06_c01.jpg scan_box=816,716,1323,965 size=700x344
2026-12-02 09:16:05 UTC  CROP  P07 P07_c01.jpg scan_box=775,967,881,1096 size=575x700
2026-12-02 09:16:05 UTC  CROP  P08 P08_c01.jpg scan_box=904,883,1236,1048 size=700x348
2026-12-02 09:16:05 UTC  CROP  P08 P08_c02.jpg scan_box=905,1006,1291,1175 size=700x306
2026-12-02 09:16:05 UTC  CROP  P09 P09_c01.jpg scan_box=501,1161,780,1380 size=700x549
2026-12-02 09:16:05 UTC  CROP  P10 P10_c01.jpg scan_box=782,1249,1314,1388 size=700x183
2026-12-02 09:16:57 UTC  READINGS  places=10 letters=20 seen_sha256=56783a9084920241ac23f81daefe2b6581ec8b9b691ee6454ff56c2c59836bf3
2026-12-02 09:18:34 UTC  APPLY  places=10 changed=4 page_sha256=7c7d00c70fe89c4528787c6aecf5dbc4a9d8e17e6c76eddb862f345beeb080c8 answers_sha256=cb70e08a9a929882a232fbdda53426f76003b08a592b4dadb813b469157ac146 unknown_commands=0
2026-12-02 09:18:34 UTC  DONE  all conditions hold
2026-12-02 09:48:22 UTC  APPLY  places=10 changed=4 page_sha256=7c7d00c70fe89c4528787c6aecf5dbc4a9d8e17e6c76eddb862f345beeb080c8 answers_sha256=7ed6a3a3856072244318999ee2d73e765d3ddef862f7b32e5f51c2faec2f9506 unknown_commands=0
2026-12-02 09:48:22 UTC  DONE  all conditions hold
2026-12-02 09:51:08 UTC  DONE  all conditions hold
```
