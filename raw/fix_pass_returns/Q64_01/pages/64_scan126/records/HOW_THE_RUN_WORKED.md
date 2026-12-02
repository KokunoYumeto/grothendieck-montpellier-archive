# How the run worked: Q64_01_64_126

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_01_64_126

Page: cote 64, scan 126. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:15:05 UTC  PLACES  places=5 pictures=1 his=0 placed_by_map=5
2026-12-02 13:16:49 UTC  CROP  P01 P01_c01.jpg scan_box=308,51,634,186 size=700x290
2026-12-02 13:16:49 UTC  CROP  P02 P02_c01.jpg scan_box=180,204,579,314 size=700x193
2026-12-02 13:16:49 UTC  CROP  P02 P02_c02.jpg scan_box=778,177,918,289 size=700x560
2026-12-02 13:16:49 UTC  CROP  P03 P03_c01.jpg scan_box=81,318,365,539 size=700x545 on=page.jpg
2026-12-02 13:16:50 UTC  CROP  P03 P03_c02.jpg scan_box=701,297,1075,418 size=700x226
2026-12-02 13:16:50 UTC  CROP  P03 P03_c03.jpg scan_box=1072,289,1471,411 size=700x214
2026-12-02 13:16:50 UTC  CROP  P04 P04_c01.jpg scan_box=769,564,840,634 size=700x690
2026-12-02 13:16:50 UTC  CROP  P05 P05_c01.jpg scan_box=859,540,1155,653 size=700x267
2026-12-02 13:16:50 UTC  CROP  P05 P05_c02.jpg scan_box=445,674,759,837 size=700x363
2026-12-02 13:16:50 UTC  CROP  P05 P05_c03.jpg scan_box=762,658,1069,792 size=700x306
2026-12-02 13:19:32 UTC  READINGS  places=5 letters=10 seen_sha256=1a7e88182d168e3004530b126a1f40965e255107827f5263462ea90691523586
2026-12-02 13:22:03 UTC  APPLY  places=5 changed=3 page_sha256=9b02e91f7caf7881ec31ef0f480a0ae498565ca65d6b7ed487b9d6e331464076 answers_sha256=1daa71e2e46156ab236fca5d0f479f1e612fb102bdfe365bde695ae5d347fc38 unknown_commands=0
2026-12-02 13:22:03 UTC  DONE  all conditions hold
2026-12-02 13:23:30 UTC  DONE  all conditions hold
```
