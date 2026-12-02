# How the run worked: Q60_06_60_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_06_60_031

Page: cote 60, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 13:48:15 UTC.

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
| a letter | 1 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:52:58 UTC  PLACES  places=5 pictures=1 his=0 placed_by_map=5
2026-12-02 12:53:26 UTC  CROP  P01 P01_c01.jpg scan_box=388,142,634,240 size=700x279
2026-12-02 12:53:27 UTC  CROP  P01 P01_c02.jpg scan_box=1194,150,1380,250 size=700x376
2026-12-02 12:53:27 UTC  CROP  P02 P02_c01.jpg scan_box=392,301,685,419 size=700x282
2026-12-02 12:53:27 UTC  CROP  P02 P02_c02.jpg scan_box=956,383,1303,489 size=700x214
2026-12-02 12:53:27 UTC  CROP  P03 P03_c01.jpg scan_box=379,594,452,665 size=700x681
2026-12-02 12:53:28 UTC  CROP  P04 P04_c01.jpg scan_box=549,587,795,674 size=700x248
2026-12-02 12:53:28 UTC  CROP  P05 P05_c01.jpg scan_box=925,583,1146,702 size=700x377
2026-12-02 12:53:58 UTC  CROP  P02 P02_c03.jpg scan_box=560,429,686,507 size=700x433
2026-12-02 12:53:58 UTC  CROP  P02 P02_c04.jpg scan_box=1405,377,1583,470 size=700x366
2026-12-02 12:54:16 UTC  READINGS  places=5 letters=9 seen_sha256=d718977a0f42acab4e61813f798d861072209475e3567bb6fe39c23ac73e3092
2026-12-02 12:56:20 UTC  APPLY  places=5 changed=2 page_sha256=d852fa14890e3f3711f6c30ff81b9de4cf2d7ccb82ed3be4b64362db16d6b620 answers_sha256=10d15e3b8a2f5c2736c9fa93d39b9cbdbbc6c436eb2f1a7e6cb575c81c61f3db unknown_commands=0
2026-12-02 12:56:21 UTC  DONE  all conditions hold
2026-12-02 13:48:15 UTC  DONE  all conditions hold
```
