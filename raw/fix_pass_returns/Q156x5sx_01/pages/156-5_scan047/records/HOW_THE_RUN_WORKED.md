# How the run worked: Q156x5sx_01_156-5_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5sx_01_156-5_047

Page: cote 156-5, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 15:58:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |

| decided by | places |
|---|---|
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:56:31 UTC  PLACES  places=2 pictures=2 his=0 placed_by_map=2
2026-12-02 15:57:25 UTC  CROP  P02 P02_c01.jpg scan_box=1436,224,1560,316 size=700x519
2026-12-02 15:57:26 UTC  CROP  P20 P20_c01.jpg scan_box=297,1773,571,1864 size=700x232
2026-12-02 15:57:26 UTC  CROP  X01 X01_c01.jpg scan_box=372,1864,494,1928 size=700x367 on=G02
2026-12-02 15:57:52 UTC  READINGS  places=2 letters=4 seen_sha256=5e07b40f627e5eff269a7f3e46c61d48303b3c23f8adaf3a7d7420f4f56c64be
2026-12-02 15:58:57 UTC  APPLY  places=2 changed=2 page_sha256=0c5c156993a15292985422a15b805f6007b797c21fae9951b19109de7827fc19 answers_sha256=1c4854da2aa86736fedde8dbf7b328fe56560283a2ea6ee291dc11ef48b588f7 unknown_commands=0
2026-12-02 15:58:57 UTC  DONE  all conditions hold
```
