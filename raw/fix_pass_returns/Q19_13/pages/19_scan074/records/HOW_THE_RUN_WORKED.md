# How the run worked: Q19_13_19_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_13_19_074

Page: cote 19, scan 74. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |

| decided by | places |
|---|---|
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:51:22 UTC  PLACES  places=4 pictures=1 his=0 placed_by_map=4
2026-12-02 08:51:48 UTC  CROP  P01 P01_c01.jpg scan_box=323,1197,530,1314 size=700x396
2026-12-02 08:51:48 UTC  CROP  P02 P02_c01.jpg scan_box=563,1214,612,1261 size=700x671
2026-12-02 08:51:48 UTC  CROP  P03 P03_c01.jpg scan_box=633,1185,757,1283 size=700x553
2026-12-02 08:51:48 UTC  CROP  P04 P04_c01.jpg scan_box=879,1189,1100,1280 size=700x288
2026-12-02 08:52:12 UTC  READINGS  places=4 letters=8 seen_sha256=a947eb9b352a3b89fe43068df3f5e1c75cba71454260dc628635691e0a0f4f09
2026-12-02 08:52:42 UTC  APPLY  places=4 changed=2 page_sha256=db09e1ceefbc50c2102483aa88b444688d4ab20d297013d25387b80815da9535 answers_sha256=9058083dbdef86fd478dc5f3b3e2aa269c0619f6e171ca5e14ef4703a9a0bbf6 unknown_commands=0
2026-12-02 08:52:42 UTC  DONE  all conditions hold
2026-12-02 09:07:13 UTC  DONE  all conditions hold
```
