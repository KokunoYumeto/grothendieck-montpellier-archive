# How the run worked: Q64_11_64_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_11_64_002

Page: cote 64, scan 2. Written by tools/done.py from out/progress.log, 2026-12-03 12:24:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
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
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:22:48 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=2
2026-12-03 12:23:16 UTC  CROP  P01 P01_c01.jpg scan_box=1046,45,1217,126 size=700x332
2026-12-03 12:23:16 UTC  CROP  P02 P02_c01.jpg scan_box=1354,143,1504,216 size=700x341
2026-12-03 12:23:44 UTC  READINGS  places=2 letters=4 seen_sha256=49698b0636202522068bbe057b4e723bc4fb14006b8739de237f74b41d07ff54
2026-12-03 12:24:17 UTC  APPLY  places=2 changed=1 page_sha256=c5938e7ca7c63a3131bab17f22ffcad228d0c21c2a58500533da34ddb546e662 answers_sha256=ba6b7496f596b4fbfe4d63f0fbf30746bf74dc0708459005a6d4327df1b5d2ac unknown_commands=0
2026-12-03 12:24:17 UTC  DONE  all conditions hold
```
