# How the run worked: Q14_03_14_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_03_14_059

Page: cote 14, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 13:39:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:19:07 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=13
2026-12-02 13:20:06 UTC  CROP  P01 P01_c01.jpg scan_box=432,364,529,449 size=700x613
2026-12-02 13:20:06 UTC  CROP  P01 P01_c02.jpg scan_box=643,516,903,585 size=700x186
2026-12-02 13:20:06 UTC  CROP  P03 P03_c01.jpg scan_box=1164,726,1315,820 size=700x436
2026-12-02 13:20:06 UTC  CROP  P04 P04_c01.jpg scan_box=1166,728,1229,828 size=441x700
2026-12-02 13:20:06 UTC  CROP  P07 P07_c01.jpg scan_box=513,1079,739,1188 size=700x338
2026-12-02 13:20:07 UTC  CROP  P12 P12_c01.jpg scan_box=403,1940,466,2040 size=441x700
2026-12-02 13:20:07 UTC  CROP  P12 P12_c02.jpg scan_box=519,1930,648,2004 size=700x402
2026-12-02 13:21:29 UTC  READINGS  places=5 letters=10 seen_sha256=6629fa085fde37befbb3082e99db957949cd3e11e7bca32d7eec950cb921dcdc
2026-12-02 13:22:50 UTC  CROP  P06 P06_c01.jpg scan_box=791,943,888,1047 size=653x700
2026-12-02 13:22:51 UTC  CROP  X01 X01_c01.jpg scan_box=1294,559,1392,645 size=700x614 on=G01
2026-12-02 13:25:08 UTC  APPLY  places=5 changed=4 page_sha256=24733869a8db8c4427f2d3c243ae2986a45858bfa2df3b59ad7f250f148d0acc answers_sha256=2577045ba0a4d5bf640e9498fe6b9d9a0c0da930c5bbdad03400d5d65a6b039d unknown_commands=0
2026-12-02 13:25:08 UTC  DONE  all conditions hold
2026-12-02 13:37:40 UTC  DONE  all conditions hold
2026-12-02 13:38:31 UTC  APPLY  places=5 changed=4 page_sha256=24733869a8db8c4427f2d3c243ae2986a45858bfa2df3b59ad7f250f148d0acc answers_sha256=1a4206dcc387fbc8878ec0adc890d26c7b847de6c89101d788c420fd3612701a unknown_commands=0
2026-12-02 13:38:31 UTC  DONE  all conditions hold
2026-12-02 13:39:16 UTC  DONE  all conditions hold
```
