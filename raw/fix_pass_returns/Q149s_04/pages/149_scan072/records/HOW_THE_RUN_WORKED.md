# How the run worked: Q149s_04_149_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_04_149_072

Page: cote 149, scan 72. Written by tools/done.py from out/progress.log, 2026-12-02 16:25:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:59:59 UTC  PLACES  places=3 pictures=4 his=0 placed_by_map=12
2026-12-02 16:00:44 UTC  CROP  P03 P03_c01.jpg scan_box=562,286,1041,391 size=700x153
2026-12-02 16:00:44 UTC  CROP  P10 P10_c01.jpg scan_box=547,1520,770,1595 size=700x235
2026-12-02 16:00:45 UTC  CROP  X01 X01_c01.jpg scan_box=872,2195,1083,2277 size=700x272 on=G04
2026-12-02 16:00:45 UTC  CROP  X01 X01_c02.jpg scan_box=550,2189,1080,2279 size=700x119 on=G04
2026-12-02 16:01:45 UTC  CROP  X01 X01_c03.jpg scan_box=1055,1611,1185,1707 size=700x517 on=G03
2026-12-02 16:02:27 UTC  READINGS  places=3 letters=4 seen_sha256=691ea8c682e834dc75be375933a2a1cb05bca7b2cd460eddad2a677f213ceb40
2026-12-02 16:24:31 UTC  APPLY  places=3 changed=2 page_sha256=441cc0141807836104650690dbeefeb1620a2cdb18334c610d08f19c7710b7f2 answers_sha256=7e30573abbfe70bb5ce57d178f10b48eff00e2a36b6ebbac536d281f809e041f unknown_commands=0
2026-12-02 16:24:31 UTC  DONE  all conditions hold
2026-12-02 16:25:46 UTC  DONE  all conditions hold
```
