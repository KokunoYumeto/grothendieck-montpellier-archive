# How the run worked: FIXS16_34_137

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS16_34_137

Page: cote 34, scan 137. Written by tools/done.py from out/progress.log, 2026-12-01 15:26:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:10:20 UTC  PLACES  places=3 pictures=2 his=0 placed_by_map=3
2026-12-01 15:10:36 UTC  CROP  P02 P02_c01.jpg scan_box=941,101,1062,180 size=700x457
2026-12-01 15:10:38 UTC  CROP  P33 P33_c01.jpg scan_box=1039,1801,1269,1878 size=700x234
2026-12-01 15:10:40 UTC  CROP  P37 P37_c01.jpg scan_box=1269,1853,1561,1970 size=700x280
2026-12-01 15:10:55 UTC  READINGS  places=3 letters=5 seen_sha256=0bf5419a047c3557ec48a5ccb23aa976dc23ff1d7094d3167b9390dba86c603d
2026-12-01 15:11:17 UTC  APPLY  places=3 changed=0 page_sha256=9dadbe52f5af62a8fd516e83d21edb61baa13a7187ec08085acf907645067b01 answers_sha256=78ea4c92b32da55d670eaf47b3520d9dc236f09cf852f74ac7ac843c0254b9b3 unknown_commands=0
2026-12-01 15:11:18 UTC  DONE  all conditions hold
2026-12-01 15:23:50 UTC  DONE  all conditions hold
2026-12-01 15:26:10 UTC  DONE  all conditions hold
```
