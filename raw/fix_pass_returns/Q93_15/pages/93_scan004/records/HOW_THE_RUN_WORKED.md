# How the run worked: Q93_15_93_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_15_93_004

Page: cote 93, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 19:51:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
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

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:44:31 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=10
2026-12-02 19:46:07 UTC  CROP  P03 P03_c01.jpg scan_box=265,344,575,417 size=700x165
2026-12-02 19:46:07 UTC  CROP  P03 P03_c02.jpg scan_box=594,334,919,412 size=700x168
2026-12-02 19:46:08 UTC  CROP  P03 P03_c03.jpg scan_box=892,301,1349,433 size=700x202 on=page.jpg
2026-12-02 19:46:08 UTC  CROP  P05 P05_c01.jpg scan_box=261,524,625,594 size=700x135
2026-12-02 19:46:09 UTC  CROP  P06 P06_c01.jpg scan_box=726,662,1201,764 size=700x150
2026-12-02 19:46:10 UTC  CROP  P06 P06_c02.jpg scan_box=725,766,1206,867 size=700x147
2026-12-02 19:46:10 UTC  CROP  P10 P10_c01.jpg scan_box=730,1267,1083,1377 size=700x218
2026-12-02 19:46:10 UTC  CROP  P10 P10_c02.jpg scan_box=1170,1299,1259,1383 size=700x661
2026-12-02 19:46:11 UTC  CROP  P12 P12_c01.jpg scan_box=1063,1061,1453,1274 size=700x382 on=G04
2026-12-02 19:47:15 UTC  READINGS  places=5 letters=5 seen_sha256=ed08da1d86768402cc1a5f5e02614d5237c251fa0b65e6d7b8a6bcfb4e866386
2026-12-02 19:51:15 UTC  APPLY  places=5 changed=4 page_sha256=59da4ca51b0579da5240c9b015c8c5f39ba91a1449d41b8e7ac216a5badc276b answers_sha256=12dadd8e3984fb745167dfb9d7ab549d2c1a276ad7390d57473269bb2642c4e8 unknown_commands=0
2026-12-02 19:51:16 UTC  DONE  all conditions hold
2026-12-02 19:51:55 UTC  DONE  all conditions hold
```
