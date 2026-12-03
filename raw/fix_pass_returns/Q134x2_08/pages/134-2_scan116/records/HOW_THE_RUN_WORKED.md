# How the run worked: Q134x2_08_134-2_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_08_134-2_116

Page: cote 134-2, scan 116. Written by tools/done.py from out/progress.log, 2026-12-03 08:28:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 3 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 1 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:20:40 UTC  PLACES  places=3 pictures=1 his=0 placed_by_map=3
2026-12-03 08:21:01 UTC  CROP  P02 P02_c01.jpg scan_box=314,313,550,383 size=700x208
2026-12-03 08:21:12 UTC  READINGS  places=3 letters=6 seen_sha256=c1c2d544e87021ff4f7200fcedf04221539dc91518790580246c319daadfe872
2026-12-03 08:21:39 UTC  APPLY  places=3 changed=0 page_sha256=a5de680a3d42bbc9f4d93e6d8a38208a3c151989971f2a0412faed0f5d07bd75 answers_sha256=bcd9aa0362405fb29f43ee79290dc242964dd336ac80dd96934911348e9955fa unknown_commands=0
2026-12-03 08:21:40 UTC  DONE  all conditions hold
2026-12-03 08:28:31 UTC  DONE  all conditions hold
```
