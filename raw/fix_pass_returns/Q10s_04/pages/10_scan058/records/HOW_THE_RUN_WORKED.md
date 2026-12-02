# How the run worked: Q10s_04_10_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_04_10_058

Page: cote 10, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 16:00:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:59:03 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=7
2026-12-02 15:59:32 UTC  CROP  P02 P02_c01.jpg scan_box=1058,79,1114,142 size=622x700
2026-12-02 15:59:32 UTC  CROP  P03 P03_c01.jpg scan_box=1483,76,1555,143 size=700x651
2026-12-02 15:59:32 UTC  CROP  P06 P06_c01.jpg scan_box=183,216,638,287 size=700x109
2026-12-02 15:59:32 UTC  CROP  P07 P07_c01.jpg scan_box=468,428,875,502 size=700x127
2026-12-02 15:59:33 UTC  CROP  X01 X01_c01.jpg scan_box=996,147,1453,214 size=700x103 on=G01
2026-12-02 15:59:57 UTC  READINGS  places=4 letters=6 seen_sha256=0943c81f71081195383b8f5ce57956e37eb441e1f2316889d655103f644b6bfa
2026-12-02 16:00:13 UTC  CROP  P07 P07_c02.jpg scan_box=1436,363,1591,422 size=700x266
2026-12-02 16:00:50 UTC  APPLY  places=4 changed=1 page_sha256=368fc6893fa14a2b61b56d17ebd5110c8606543d2c8d624980d40dfbaf0dd454 answers_sha256=21d1b5f8936b37e3bf24922692dc9b9febaf4ae83b96d4a30e0d8c90c4c2caef unknown_commands=0
2026-12-02 16:00:50 UTC  DONE  all conditions hold
```
