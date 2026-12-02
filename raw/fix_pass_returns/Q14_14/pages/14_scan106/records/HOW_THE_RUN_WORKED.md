# How the run worked: Q14_14_14_106

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_14_14_106

Page: cote 14, scan 106. Written by tools/done.py from out/progress.log, 2026-12-02 13:02:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:52:16 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=4
2026-12-02 12:53:35 UTC  CROP  P01 P01_c01.jpg scan_box=531,336,677,429 size=700x446
2026-12-02 12:53:35 UTC  CROP  P02 P02_c01.jpg scan_box=276,827,444,939 size=700x467
2026-12-02 12:53:35 UTC  CROP  P02 P02_c02.jpg scan_box=514,829,800,915 size=700x210
2026-12-02 12:53:36 UTC  CROP  P03 P03_c01.jpg scan_box=851,1249,1105,1474 size=700x620 on=G02
2026-12-02 12:53:36 UTC  CROP  P04 P04_c01.jpg scan_box=852,1752,1206,2072 size=700x633
2026-12-02 12:53:36 UTC  CROP  P07 P07_c01.jpg scan_box=1267,1984,1660,2136 size=700x271 on=G04
2026-12-02 12:54:48 UTC  CROP  P02 P02_c03.jpg scan_box=569,951,827,1078 size=700x345
2026-12-02 12:54:48 UTC  CROP  P07 P07_c02.jpg scan_box=1459,2075,1663,2135 size=700x206 on=G04
2026-12-02 12:55:27 UTC  READINGS  places=5 letters=9 seen_sha256=2350977eccfc6f66f3ac921b28ed81b6827e32351d5823bc435595b60eb9cb3c
2026-12-02 12:58:34 UTC  APPLY  places=5 changed=5 page_sha256=c6bda48d87177b3b066548f27d329eb65a760f98c5cd7cf7a6db858dcfe09c5b answers_sha256=d43497961170fd9ea23f21a1021cef77ade7c623f54dfc3abdb2e8c89027f9ce unknown_commands=0
2026-12-02 12:58:34 UTC  DONE  all conditions hold
2026-12-02 13:02:32 UTC  DONE  all conditions hold
```
