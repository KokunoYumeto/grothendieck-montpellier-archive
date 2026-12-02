# How the run worked: Q142s_01_142_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_01_142_004

Page: cote 142, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 15:48:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:43:43 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=13
2026-12-02 15:45:06 UTC  CROP  P06 P06_c01.jpg scan_box=374,779,657,890 size=700x275
2026-12-02 15:45:06 UTC  CROP  P08 P08_c01.jpg scan_box=772,1138,1000,1218 size=700x246
2026-12-02 15:45:06 UTC  CROP  P10 P10_c01.jpg scan_box=1029,1576,1344,1707 size=700x291
2026-12-02 15:45:06 UTC  CROP  P11 P11_c01.jpg scan_box=1358,1587,1512,1688 size=700x459
2026-12-02 15:45:06 UTC  CROP  P12 P12_c01.jpg scan_box=1086,1908,1270,2030 size=700x464
2026-12-02 15:45:07 UTC  CROP  P13 P13_c01.jpg scan_box=661,2095,923,2188 size=700x248
2026-12-02 15:45:07 UTC  CROP  P14 P14_c01.jpg scan_box=1238,355,1535,503 size=700x349 on=G02
2026-12-02 15:45:07 UTC  CROP  P16 P16_c01.jpg scan_box=19,2259,215,2343 size=700x300
2026-12-02 15:46:07 UTC  READINGS  places=8 letters=12 seen_sha256=5864c711f7ffc7d89a6ec625e67b19850794bfd1c998680bb731e97e65cfbe0d
2026-12-02 15:46:53 UTC  CROP  X01 X01_c01.jpg scan_box=1226,767,1471,859 size=700x263 on=G02
2026-12-02 15:46:53 UTC  CROP  X02 X02_c01.jpg scan_box=1124,1185,1429,1284 size=700x227 on=G03
2026-12-02 15:48:21 UTC  APPLY  places=8 changed=5 page_sha256=2a8a9143fb7761682232f5e9f61222dca94084092d7af34246a2568b208972de answers_sha256=5b9785d7bbd036c1f386b430f6adf1831ed82e3411ed2cd25f8676057fed50d3 unknown_commands=0
2026-12-02 15:48:21 UTC  DONE  all conditions hold
```
