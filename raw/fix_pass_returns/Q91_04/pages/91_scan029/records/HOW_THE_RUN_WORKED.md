# How the run worked: Q91_04_91_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_04_91_029

Page: cote 91, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 13:30:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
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
| PAGE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:06:11 UTC  PLACES  places=2 pictures=2 his=0 placed_by_map=5
2026-12-02 13:06:49 UTC  CROP  P02 P02_c01.jpg scan_box=390,236,727,353 size=700x243
2026-12-02 13:06:50 UTC  CROP  P02 P02_c02.jpg scan_box=750,241,1327,361 size=700x146
2026-12-02 13:06:50 UTC  CROP  P04 P04_c01.jpg scan_box=1477,473,1594,555 size=700x491
2026-12-02 13:06:50 UTC  CROP  X01 X01_c01.jpg scan_box=316,75,608,176 size=700x242 on=G01
2026-12-02 13:07:06 UTC  READINGS  places=2 letters=4 seen_sha256=7aaf9f140d30431bb543a0318b53be89a4f554228c42e745d17d9e8e8fbbd41c
2026-12-02 13:07:53 UTC  APPLY  places=2 changed=3 page_sha256=9666c0ad7daa7db7d63971ade175ea3adaee6f9a3c2d15829a03f423f7c3673b answers_sha256=bcab0bf3ebb123ed9825e5745087ae6258198dae4eac1fef046e8129597a6ff2 unknown_commands=0
2026-12-02 13:07:54 UTC  DONE  all conditions hold
2026-12-02 13:30:36 UTC  DONE  all conditions hold
```
