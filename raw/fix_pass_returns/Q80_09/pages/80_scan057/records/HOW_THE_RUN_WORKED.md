# How the run worked: Q80_09_80_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_09_80_057

Page: cote 80, scan 57. Written by tools/done.py from out/progress.log, 2026-12-02 12:12:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:07:24 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=0
2026-12-02 12:08:06 UTC  CROP  P01 P01_c01.jpg scan_box=118,304,181,354 size=700x556 on=page.jpg
2026-12-02 12:08:06 UTC  CROP  P04 P04_c01.jpg scan_box=681,304,847,433 size=700x544 on=page.jpg
2026-12-02 12:08:30 UTC  READINGS  places=2 letters=3 seen_sha256=d4236f79427cc0f1026ace038b1d3593789d435849de322694abe6194e3b0c39
2026-12-02 12:09:06 UTC  CROP  P01 P01_c02.jpg scan_box=273,260,311,301 size=649x700 on=page.jpg
2026-12-02 12:10:03 UTC  APPLY  places=2 changed=1 page_sha256=ecb64f0a7d42f8f370d3402d200872b8d9f3aa207f8f477cf9a0985df09a2622 answers_sha256=87ba824c69214af940eb2fe8a216074bc393650cf2bb188aa0d15d5d3ae624ab unknown_commands=0
2026-12-02 12:10:04 UTC  DONE  all conditions hold
2026-12-02 12:12:57 UTC  DONE  all conditions hold
```
