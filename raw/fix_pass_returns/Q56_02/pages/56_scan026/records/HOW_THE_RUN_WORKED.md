# How the run worked: Q56_02_56_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_02_56_026

Page: cote 56, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 13:07:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| changed, without a close-up | 1 |

Changed without a close-up: X05 (none (G03 x0.75)).

## The log

```
2026-12-02 12:50:12 UTC  PLACES  places=3 pictures=3 his=0 placed_by_map=5
2026-12-02 12:50:58 UTC  CROP  P04 P04_c01.jpg scan_box=279,843,626,1104 size=700x527 on=G03
2026-12-02 12:50:58 UTC  CROP  P04 P04_c02.jpg scan_box=328,1098,1006,1242 size=700x149 on=G03
2026-12-02 12:50:58 UTC  CROP  P06 P06_c01.jpg scan_box=1325,338,1668,774 size=551x700 on=G02
2026-12-02 12:50:58 UTC  CROP  P06 P06_c02.jpg scan_box=1352,769,1664,1042 size=700x612 on=G02
2026-12-02 12:50:59 UTC  CROP  P07 P07_c01.jpg scan_box=1158,1033,1662,1141 size=700x150 on=G03
2026-12-02 12:52:11 UTC  READINGS  places=3 letters=4 seen_sha256=ce90189a524c1a67e80f32d136816ba6e44ca7c3b8f7ebf83e2a1f31bde971ee
2026-12-02 12:56:14 UTC  CROP  X01 X01_c01.jpg scan_box=329,1446,1056,1653 size=700x199 on=G03
2026-12-02 12:56:14 UTC  CROP  X02 X02_c01.jpg scan_box=546,1094,1005,1222 size=700x195 on=G03
2026-12-02 12:56:15 UTC  CROP  X03 X03_c01.jpg scan_box=648,1456,1054,1610 size=700x266 on=G03
2026-12-02 12:57:47 UTC  APPLY  places=3 changed=8 page_sha256=f324d9bf15525eb50e33bc00552aa98de67ca1bf25737ffa222b9d25fc656969 answers_sha256=787c373ec334123609b5d5a50b9f4979680487c400d80a6d9d52c08a5d4d26b5 unknown_commands=4
2026-12-02 12:57:47 UTC  DONE-NOT-YET  1 missing
2026-12-02 12:58:13 UTC  CROP  X04 X04_c01.jpg scan_box=368,888,501,954 size=700x347 on=G03
2026-12-02 12:58:40 UTC  APPLY  places=3 changed=8 page_sha256=f324d9bf15525eb50e33bc00552aa98de67ca1bf25737ffa222b9d25fc656969 answers_sha256=787c373ec334123609b5d5a50b9f4979680487c400d80a6d9d52c08a5d4d26b5 unknown_commands=4
2026-12-02 12:58:40 UTC  DONE  all conditions hold
2026-12-02 13:07:12 UTC  DONE  all conditions hold
```
