# How the run worked: Q156x3s_01_156-3_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x3s_01_156-3_006

Page: cote 156-3, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 15:53:47 UTC.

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
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:50:56 UTC  PLACES  places=3 pictures=3 his=0 placed_by_map=8
2026-12-02 15:51:38 UTC  CROP  P04 P04_c01.jpg scan_box=582,809,768,921 size=700x422
2026-12-02 15:51:38 UTC  CROP  P05 P05_c01.jpg scan_box=891,758,1325,848 size=700x145
2026-12-02 15:51:38 UTC  CROP  P06 P06_c01.jpg scan_box=568,1105,666,1185 size=700x571
2026-12-02 15:51:39 UTC  CROP  X01 X01_c01.jpg scan_box=306,110,965,231 size=700x129 on=G01
2026-12-02 15:51:39 UTC  CROP  X01 X01_c02.jpg scan_box=1011,98,1514,219 size=700x168 on=G01
2026-12-02 15:52:29 UTC  READINGS  places=3 letters=3 seen_sha256=82fe8aa2c06032fb8faf1e30dc23be650628422f6f4176258c40b18320ba5e4d
2026-12-02 15:53:47 UTC  APPLY  places=3 changed=4 page_sha256=e9e0c7317c2c15d04fdbfbfd4e8832fbe79eb608e43e02c89da5b019a48c8ad9 answers_sha256=ed16f58cd3b252d63540ed97bd02751c25ecd11969405110dc36cb00ae77f219 unknown_commands=0
2026-12-02 15:53:47 UTC  DONE  all conditions hold
```
