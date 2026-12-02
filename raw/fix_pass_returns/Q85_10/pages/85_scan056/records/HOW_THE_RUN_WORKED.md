# How the run worked: Q85_10_85_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_10_85_056

Page: cote 85, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 12:12:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:05:34 UTC  PLACES  places=6 pictures=2 his=0 placed_by_map=5
2026-12-02 12:06:59 UTC  CROP  P01 P01_c01.jpg scan_box=603,79,718,234 size=519x700
2026-12-02 12:06:59 UTC  CROP  P02 P02_c01.jpg scan_box=346,273,508,369 size=700x415
2026-12-02 12:07:00 UTC  CROP  P03 P03_c01.jpg scan_box=742,259,900,400 size=700x625
2026-12-02 12:07:00 UTC  CROP  P03 P03_c02.jpg scan_box=1322,461,1613,599 size=700x332
2026-12-02 12:07:00 UTC  CROP  P04 P04_c01.jpg scan_box=120,380,292,592 size=568x700 on=page.jpg
2026-12-02 12:07:00 UTC  CROP  P05 P05_c01.jpg scan_box=532,577,638,671 size=700x621
2026-12-02 12:07:00 UTC  CROP  P05 P05_c02.jpg scan_box=661,577,876,690 size=700x368
2026-12-02 12:07:00 UTC  CROP  P06 P06_c01.jpg scan_box=350,780,1010,897 size=700x124
2026-12-02 12:08:10 UTC  READINGS  places=6 letters=12 seen_sha256=9700d15ea9a6f396b65405d3fdeca3837ce83f90b4676fd65123b4729bf4aba4
2026-12-02 12:09:49 UTC  CROP  X02 X02_c01.jpg scan_box=500,1152,1101,1396 size=700x284 on=page.jpg
2026-12-02 12:09:49 UTC  CROP  X01 X01_c01.jpg scan_box=180,472,232,568 size=379x700 on=page.jpg
2026-12-02 12:11:30 UTC  APPLY  places=6 changed=3 page_sha256=097a836f9db8aa251087adf602f3126ae72aa8793ae0c351a71a5587f5cba1de answers_sha256=b8e52070180db78723b6d075b4264e9c6caef1b1e375c7c1fdd5e657f08edd7a unknown_commands=0
2026-12-02 12:11:31 UTC  DONE  all conditions hold
2026-12-02 12:12:27 UTC  DONE  all conditions hold
```
