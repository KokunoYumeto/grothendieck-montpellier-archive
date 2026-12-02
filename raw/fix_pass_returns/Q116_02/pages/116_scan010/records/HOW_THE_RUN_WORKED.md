# How the run worked: Q116_02_116_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q116_02_116_010

Page: cote 116, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 19:44:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:32:44 UTC  PLACES  places=5 pictures=2 his=0 placed_by_map=5
2026-12-02 19:34:16 UTC  CROP  P02 P02_c01.jpg scan_box=787,100,970,214 size=700x436
2026-12-02 19:34:16 UTC  CROP  P03 P03_c01.jpg scan_box=693,232,906,350 size=700x388
2026-12-02 19:34:17 UTC  CROP  P04 P04_c01.jpg scan_box=491,369,903,600 size=700x392 on=G01
2026-12-02 19:34:18 UTC  CROP  P04 P04_c02.jpg scan_box=924,342,1366,597 size=700x404 on=G01
2026-12-02 19:34:19 UTC  CROP  P04 P04_c03.jpg scan_box=788,578,1116,700 size=700x260
2026-12-02 19:34:21 UTC  CROP  P04 P04_c04.jpg scan_box=1458,570,1661,702 size=700x455
2026-12-02 19:34:22 UTC  CROP  P05 P05_c01.jpg scan_box=231,726,535,1066 size=626x700 on=page.jpg
2026-12-02 19:34:23 UTC  CROP  P06 P06_c01.jpg scan_box=1414,1828,1638,2287 size=342x700 on=page.jpg
2026-12-02 19:36:55 UTC  CROP  P05 P05_c02.jpg scan_box=271,738,384,858 size=659x700 on=page.jpg
2026-12-02 19:38:58 UTC  READINGS  places=5 letters=10 seen_sha256=95a09e9c7d207cedd00f0cc0bd9ab7b0a83c73d98010ca991f667ae6dd377f5b
2026-12-02 19:43:31 UTC  APPLY  places=5 changed=3 page_sha256=ce9f3cf62fddc85ea5b3c294ae7a6ceab18594a80d305a1fb94407d114c63983 answers_sha256=123e79aca3f22ba2f2f919d0666ccad436cbaa4a05c2b1d6abf4d761c9b9014c unknown_commands=0
2026-12-02 19:43:31 UTC  DONE  all conditions hold
2026-12-02 19:44:04 UTC  DONE  all conditions hold
```
