# How the run worked: Q131_05_131_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_05_131_003

Page: cote 131, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 09:43:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |

| decided by | places |
|---|---|
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:21:13 UTC  PLACES  places=10 pictures=2 his=0 placed_by_map=10
2026-12-02 09:21:43 UTC  CROP  P01 P01_c01.jpg scan_box=504,401,758,463 size=700x171
2026-12-02 09:21:43 UTC  CROP  P02 P02_c01.jpg scan_box=801,452,876,512 size=700x560
2026-12-02 09:21:43 UTC  CROP  P03 P03_c01.jpg scan_box=471,563,770,647 size=700x197
2026-12-02 09:21:44 UTC  CROP  P04 P04_c01.jpg scan_box=799,500,987,579 size=700x294
2026-12-02 09:21:44 UTC  CROP  P05 P05_c01.jpg scan_box=1024,504,1099,575 size=700x663
2026-12-02 09:21:44 UTC  CROP  P06 P06_c01.jpg scan_box=1143,501,1221,576 size=700x673
2026-12-02 09:21:44 UTC  CROP  P09 P09_c01.jpg scan_box=479,719,818,799 size=700x165
2026-12-02 09:21:44 UTC  CROP  P10 P10_c01.jpg scan_box=253,804,650,909 size=700x185
2026-12-02 09:22:29 UTC  READINGS  places=10 letters=20 seen_sha256=36986eb58479e494453f85eb031c0ace5438abd3a7fc72e6c52193729e967c4a
2026-12-02 09:23:23 UTC  CROP  X01 X01_c01.jpg scan_box=663,776,1000,885 size=700x226 on=G02
2026-12-02 09:24:25 UTC  APPLY  places=10 changed=4 page_sha256=ed251bc18e66e6578b2e2d436a8fa9a7d9c9db57c70ba6db150d7d397f4caf7f answers_sha256=db48a05686440aaa39aaf7e3608deea110ffc9dfa86194aaad053d2c2d8a5917 unknown_commands=0
2026-12-02 09:24:25 UTC  DONE  all conditions hold
2026-12-02 09:42:19 UTC  APPLY  places=10 changed=4 page_sha256=ed251bc18e66e6578b2e2d436a8fa9a7d9c9db57c70ba6db150d7d397f4caf7f answers_sha256=6b1303d90eac999c7873d2f10a6adb3f37c775f88b1cbb10f2332951dc98e56c unknown_commands=0
2026-12-02 09:42:19 UTC  DONE  all conditions hold
2026-12-02 09:43:19 UTC  DONE  all conditions hold
```
