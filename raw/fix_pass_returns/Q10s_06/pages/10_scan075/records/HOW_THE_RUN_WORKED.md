# How the run worked: Q10s_06_10_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_06_10_075

Page: cote 10, scan 75. Written by tools/done.py from out/progress.log, 2026-12-02 15:48:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:44:37 UTC  PLACES  places=12 pictures=7 his=0 placed_by_map=36
2026-12-02 15:45:56 UTC  CROP  P04 P04_c01.jpg scan_box=1136,404,1340,471 size=700x230
2026-12-02 15:45:56 UTC  CROP  P05 P05_c01.jpg scan_box=1131,471,1380,543 size=700x202
2026-12-02 15:45:56 UTC  CROP  P06 P06_c01.jpg scan_box=265,617,525,680 size=700x170
2026-12-02 15:45:56 UTC  CROP  P11 P11_c01.jpg scan_box=1192,823,1245,871 size=700x634
2026-12-02 15:45:57 UTC  CROP  X01 X01_c01.jpg scan_box=814,881,902,946 size=700x517 on=G03
2026-12-02 15:45:57 UTC  CROP  X01 X01_c02.jpg scan_box=1113,953,1233,1013 size=700x350 on=G03
2026-12-02 15:45:57 UTC  CROP  P14 P14_c01.jpg scan_box=1297,1032,1565,1095 size=700x165
2026-12-02 15:45:57 UTC  CROP  P26 P26_c01.jpg scan_box=1216,1507,1281,1567 size=700x646
2026-12-02 15:45:57 UTC  CROP  P29 P29_c01.jpg scan_box=1483,1637,1559,1708 size=700x654
2026-12-02 15:45:58 UTC  CROP  P34 P34_c01.jpg scan_box=247,1959,306,2033 size=558x700
2026-12-02 15:45:58 UTC  CROP  P35 P35_c01.jpg scan_box=402,1958,517,2022 size=700x390
2026-12-02 15:45:58 UTC  CROP  P37 P37_c01.jpg scan_box=80,1613,137,1707 size=424x700 on=G05
2026-12-02 15:45:58 UTC  CROP  P38 P38_c01.jpg scan_box=20,186,266,261 size=700x213
2026-12-02 15:45:58 UTC  CROP  P40 P40_c01.jpg scan_box=13,437,338,691 size=700x547
2026-12-02 15:46:46 UTC  READINGS  places=12 letters=13 seen_sha256=0b94623bcdeba85baba18ce8ff7de0ed3042ebcd8cd67cfbc33cb82a27d63af7
2026-12-02 15:48:28 UTC  APPLY  places=12 changed=9 page_sha256=dbabdd3d4653b877cb87a18d3d636842dd2ff064e3d7fbf949b8bdbb377e5609 answers_sha256=cc9fd41856ea68e969e797330ef4fe5fb615e13e3e04512d7a276678ac01d8ca unknown_commands=0
2026-12-02 15:48:28 UTC  DONE  all conditions hold
```
