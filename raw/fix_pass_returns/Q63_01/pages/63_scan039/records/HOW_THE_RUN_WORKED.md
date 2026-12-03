# How the run worked: Q63_01_63_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63_01_63_039

Page: cote 63, scan 39. Written by tools/done.py from out/progress.log, 2026-12-03 08:26:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:19:42 UTC  PLACES  places=1 pictures=5 his=0 placed_by_map=21
2026-12-03 08:20:37 UTC  CROP  P10 P10_c01.jpg scan_box=1063,744,1201,835 size=700x462
2026-12-03 08:20:37 UTC  CROP  P10 P10_c02.jpg scan_box=1404,722,1549,811 size=700x430
2026-12-03 08:20:38 UTC  CROP  X01 X01_c01.jpg scan_box=1266,1278,1403,1360 size=700x419 on=G04
2026-12-03 08:20:38 UTC  CROP  P21 P21_c01.jpg scan_box=1188,1690,1502,1774 size=700x187 on=G05
2026-12-03 08:21:02 UTC  READINGS  places=1 letters=1 seen_sha256=120fe2cfddaabcbc99efd50b1ccb7c9e10eb3c52f5041c61203507dd9d67893f
2026-12-03 08:21:36 UTC  APPLY  places=1 changed=1 page_sha256=6556d7443485add0943ab7c4dd0537dad27f076f31f9a7855eb314bb319ba427 answers_sha256=1d1982b4b46890874b227ed63a27768ee4429ddcaa380788b0963e1f1aab0c25 unknown_commands=0
2026-12-03 08:21:36 UTC  DONE  all conditions hold
2026-12-03 08:26:39 UTC  DONE  all conditions hold
```
