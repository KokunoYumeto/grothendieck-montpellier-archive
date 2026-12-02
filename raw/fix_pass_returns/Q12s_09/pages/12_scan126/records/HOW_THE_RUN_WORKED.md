# How the run worked: Q12s_09_12_126

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_09_12_126

Page: cote 12, scan 126. Written by tools/done.py from out/progress.log, 2026-12-02 15:54:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| a letter | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:52:11 UTC  PLACES  places=1 pictures=7 his=0 placed_by_map=37
2026-12-02 15:52:41 UTC  CROP  P31 P31_c01.jpg scan_box=511,1309,768,1365 size=700x153 on=G05
2026-12-02 15:52:59 UTC  READINGS  places=1 letters=2 seen_sha256=6887f658cdd731445120035261c7a635cad9c9f9da194c34305141c82843da71
2026-12-02 15:53:20 UTC  CROP  X01 X01_c01.jpg scan_box=465,1849,693,1899 size=700x154 on=G07
2026-12-02 15:54:04 UTC  APPLY  places=1 changed=0 page_sha256=1bee55e56b267665af610b67378d74adbc66c489814d1479d9089d7740c50393 answers_sha256=9dbcfd537b70ad1c72aa9f1066ff60be87dba4fb14b9903ead8bb6de96c28f76 unknown_commands=0
2026-12-02 15:54:04 UTC  DONE  all conditions hold
```
