# How the run worked: Q83_03_83_192

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_03_83_192

Page: cote 83, scan 192. Written by tools/done.py from out/progress.log, 2026-12-02 19:31:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:29:22 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=8
2026-12-02 19:29:57 UTC  CROP  P01 P01_c01.jpg scan_box=225,120,330,179 size=700x393
2026-12-02 19:29:58 UTC  CROP  P04 P04_c01.jpg scan_box=553,993,716,1071 size=700x335
2026-12-02 19:29:59 UTC  CROP  P06 P06_c01.jpg scan_box=1220,1947,1488,2058 size=700x290
2026-12-02 19:30:00 UTC  CROP  P08 P08_c01.jpg scan_box=836,2206,1176,2320 size=700x235
2026-12-02 19:30:26 UTC  READINGS  places=4 letters=7 seen_sha256=9344c951e9b17a76d6f6aac866564cdc10cdeb91b86226e17dd6227d2eb3240a
2026-12-02 19:31:12 UTC  APPLY  places=4 changed=2 page_sha256=d676cd02e9ab1c0876cc2347f4c4b382f15e48ec95c9bbed7cf86252014f1fc6 answers_sha256=f36bc8f0485e1d9f0e9d4748ce47f6bf23f1ae2fd0ae2ad42c35fe01ca92ec90 unknown_commands=0
2026-12-02 19:31:12 UTC  DONE  all conditions hold
```
