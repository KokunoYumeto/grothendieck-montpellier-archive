# How the run worked: Q154_02_154_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_02_154_051

Page: cote 154, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:20:40 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 08:21:56 UTC  CROP  P01 P01_c01.jpg scan_box=342,176,521,267 size=700x356
2026-12-02 08:21:56 UTC  CROP  P01 P01_c02.jpg scan_box=1034,1431,1480,1535 size=700x163
2026-12-02 08:21:56 UTC  CROP  P01 P01_c03.jpg scan_box=472,660,1126,749 size=700x95
2026-12-02 08:23:51 UTC  READINGS  places=1 letters=2 seen_sha256=ae8fd34d9d9585781634709aebe151ce99484ee75ecaa13839f3f04b65eacb74
2026-12-02 08:33:47 UTC  APPLY  places=1 changed=1 page_sha256=676160c3b013d12cde64ef8d2a4dc7e9d960e59df1445018d8fcd69e1ee32750 answers_sha256=1beed0b716aafce6d21b73caf88730d6c073be04dddb370c8f061bfe8e41cbe0 unknown_commands=0
2026-12-02 08:33:48 UTC  DONE  all conditions hold
2026-12-02 09:12:48 UTC  DONE  all conditions hold
```
