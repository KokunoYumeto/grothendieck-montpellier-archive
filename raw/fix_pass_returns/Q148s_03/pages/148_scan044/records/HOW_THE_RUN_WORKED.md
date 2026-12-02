# How the run worked: Q148s_03_148_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_03_148_044

Page: cote 148, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 16:35:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:57:07 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=8
2026-12-02 16:00:07 UTC  CROP  P02 P02_c01.jpg scan_box=1346,600,1620,734 size=700x342
2026-12-02 16:00:07 UTC  CROP  P05 P05_c01.jpg scan_box=658,1739,770,1817 size=700x488
2026-12-02 16:00:07 UTC  CROP  P10 P10_c01.jpg scan_box=1218,63,1673,498 size=700x669 on=page.jpg
2026-12-02 16:00:07 UTC  CROP  P10 P10_c02.jpg scan_box=1206,410,1673,764 size=700x531 on=page.jpg
2026-12-02 16:00:08 UTC  CROP  P11 P11_c01.jpg scan_box=21,1671,284,1959 size=639x700
2026-12-02 16:00:08 UTC  CROP  X04 X04_c01.jpg scan_box=609,1969,908,2122 size=700x358 on=G03
2026-12-02 16:00:08 UTC  CROP  X04 X04_c02.jpg scan_box=1063,1969,1354,2111 size=700x342 on=G03
2026-12-02 16:00:08 UTC  CROP  X01 X01_c01.jpg scan_box=696,428,870,554 size=700x507 on=G01
2026-12-02 16:00:08 UTC  CROP  X02 X02_c01.jpg scan_box=670,918,863,1042 size=700x450 on=G02
2026-12-02 16:00:08 UTC  CROP  X03 X03_c01.jpg scan_box=658,1612,831,1742 size=700x526 on=G03
2026-12-02 16:02:12 UTC  READINGS  places=5 letters=6 seen_sha256=45e9a45a4702334bb837f8d22c5fdd86dfb7610ce7a0d28fd6fbe0730bd04ca6
2026-12-02 16:05:30 UTC  CROP  X05 X05_c01.jpg scan_box=1145,589,1626,738 size=700x217 on=G02
2026-12-02 16:26:16 UTC  APPLY  places=5 changed=9 page_sha256=37b3a69d56204d8dc492d5dc89e2f5747e8860052dc963d9548e57e74a409499 answers_sha256=8557451d77aa52e586ac633294030c156cf8b20ffb9b8cb9781028edceea60d5 unknown_commands=0
2026-12-02 16:26:16 UTC  DONE  all conditions hold
2026-12-02 16:35:57 UTC  DONE  all conditions hold
```
