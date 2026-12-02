# How the run worked: Q23_05_23_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_05_23_047

Page: cote 23, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 19:37:51 UTC.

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
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:35:51 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=4
2026-12-02 19:36:10 UTC  CROP  P01 P01_c01.jpg scan_box=1016,45,1526,185 size=700x192
2026-12-02 19:36:11 UTC  CROP  P03 P03_c01.jpg scan_box=996,1057,1096,1146 size=700x623
2026-12-02 19:36:12 UTC  CROP  P04 P04_c01.jpg scan_box=1386,1048,1485,1132 size=700x594
2026-12-02 19:36:45 UTC  READINGS  places=1 letters=2 seen_sha256=04bd554aa442345efe400d79864fc71a4fb37f2499d73172bb11304904e1962d
2026-12-02 19:37:31 UTC  APPLY  places=1 changed=1 page_sha256=7adcabb92c35a0d5f2ce1fcef90f8270fb53317c79cc54b58fba3542057917b0 answers_sha256=bdd9335de4a426d3200629de19e8c21dd365ce242046cd3acdad3759018dd3a1 unknown_commands=0
2026-12-02 19:37:31 UTC  DONE  all conditions hold
2026-12-02 19:37:51 UTC  DONE  all conditions hold
```
