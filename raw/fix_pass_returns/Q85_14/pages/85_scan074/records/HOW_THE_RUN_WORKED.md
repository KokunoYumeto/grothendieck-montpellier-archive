# How the run worked: Q85_14_85_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_14_85_074

Page: cote 85, scan 74. Written by tools/done.py from out/progress.log, 2026-12-02 09:16:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| open | 1 |

| decided by | places |
|---|---|
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:40:16 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=7
2026-12-02 08:40:54 UTC  CROP  P01 P01_c01.jpg scan_box=1194,85,1449,230 size=700x398
2026-12-02 08:40:54 UTC  CROP  P01 P01_c02.jpg scan_box=1209,237,1480,329 size=700x238
2026-12-02 08:40:55 UTC  CROP  P05 P05_c01.jpg scan_box=540,815,754,905 size=700x294
2026-12-02 08:40:55 UTC  CROP  P06 P06_c01.jpg scan_box=641,902,965,1035 size=700x287
2026-12-02 08:40:55 UTC  CROP  P07 P07_c01.jpg scan_box=1262,916,1410,995 size=700x374
2026-12-02 08:41:37 UTC  READINGS  places=4 letters=8 seen_sha256=8365ac999c9d55a3e7ca69f2cfd470472c129abf05de349f332773e6586f8e54
2026-12-02 08:42:55 UTC  APPLY  places=4 changed=1 page_sha256=949cc73ce3523a674449c965dc548193b8b9801f0fed7682de88bc9dd4b6e49b answers_sha256=e63683f6a02c0987f04f2745a4997d15deff8c5a0006f40ce5fb4414239f8396 unknown_commands=0
2026-12-02 08:42:55 UTC  DONE  all conditions hold
2026-12-02 09:16:15 UTC  DONE  all conditions hold
```
