# How the run worked: Q134x2_19_134-2_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_19_134-2_013

Page: cote 134-2, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 13:24:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:43:25 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=8
2026-12-02 12:44:28 UTC  CROP  P02 P02_c01.jpg scan_box=1558,407,1683,451 size=700x246
2026-12-02 12:44:28 UTC  CROP  P03 P03_c01.jpg scan_box=576,617,671,662 size=700x332
2026-12-02 12:44:28 UTC  CROP  P05 P05_c01.jpg scan_box=787,670,870,732 size=700x523
2026-12-02 12:44:29 UTC  CROP  P06 P06_c01.jpg scan_box=1498,667,1684,721 size=700x203
2026-12-02 12:44:59 UTC  READINGS  places=4 letters=8 seen_sha256=3f823daeb84542d574b06fb3a7f22c79afdd75146f6f2d1287e505d1c8d17265
2026-12-02 12:46:06 UTC  CROP  X01 X01_c01.jpg scan_box=519,75,1146,152 size=700x86 on=page.jpg
2026-12-02 12:46:06 UTC  CROP  X02 X02_c01.jpg scan_box=342,299,449,348 size=700x321 on=G01
2026-12-02 12:47:46 UTC  APPLY  places=4 changed=3 page_sha256=6b8514f0fbabfe185a6bbb0a4653f556dafe458f9305dd445d51adadba5d845c answers_sha256=931a259bcfccac68573e4eb3478e3fa972395eeb24c7f6c8e98a48dfacafd44f unknown_commands=0
2026-12-02 12:47:46 UTC  DONE  all conditions hold
2026-12-02 12:48:10 UTC  APPLY  places=4 changed=4 page_sha256=9bfef6f736f400c8add4da7be5bd0a242263726aa7b6286873728019a5999723 answers_sha256=d924816a610236924d004b89d04931d34b976ea2da4156a088b046c3d2d0f9ef unknown_commands=0
2026-12-02 12:48:10 UTC  DONE  all conditions hold
2026-12-02 13:24:50 UTC  DONE  all conditions hold
```
