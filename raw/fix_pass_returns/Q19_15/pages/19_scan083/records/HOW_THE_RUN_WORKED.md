# How the run worked: Q19_15_19_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_15_19_083

Page: cote 19, scan 83. Written by tools/done.py from out/progress.log, 2026-12-02 13:04:30 UTC.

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
| INK | 1 |

| confidence | places |
|---|---|
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:23:47 UTC  PLACES  places=1 pictures=0 his=0 placed_by_map=0
2026-12-02 12:24:05 UTC  CROP  P01 P01_c01.jpg scan_box=1470,111,1789,224 size=700x248
2026-12-02 12:24:05 UTC  CROP  P01 P01_c02.jpg scan_box=679,331,853,426 size=700x382
2026-12-02 12:24:06 UTC  CROP  P01 P01_c03.jpg scan_box=530,2185,659,2281 size=700x521
2026-12-02 12:24:34 UTC  READINGS  places=1 letters=1 seen_sha256=8ffdf4768baffdedf24600837928c03252e11fe5ce138bb8f27375ac17102902
2026-12-02 12:25:30 UTC  APPLY  places=1 changed=0 page_sha256=93f1fe1d67e37b56f957b9660142335224156cc25623a33a807ab15c21554c7b answers_sha256=c8e79838dd260e800b2fb9fc911c55e5258f338727bfb4ec08220b4ff196dc6f unknown_commands=0
2026-12-02 12:25:30 UTC  DONE  all conditions hold
2026-12-02 13:04:30 UTC  DONE  all conditions hold
```
