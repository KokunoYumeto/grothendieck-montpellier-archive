# How the run worked: Q132_02_132_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q132_02_132_012

Page: cote 132, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 12:38:13 UTC.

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
| open | 3 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:21:21 UTC  PLACES  places=3 pictures=1 his=0 placed_by_map=3
2026-12-02 12:22:25 UTC  CROP  P01 P01_c01.jpg scan_box=511,69,843,159 size=700x190
2026-12-02 12:22:26 UTC  CROP  P02 P02_c01.jpg scan_box=319,199,633,381 size=700x406
2026-12-02 12:22:26 UTC  CROP  P02 P02_c02.jpg scan_box=1153,210,1672,304 size=700x127
2026-12-02 12:22:26 UTC  CROP  P03 P03_c01.jpg scan_box=962,431,1052,501 size=700x544
2026-12-02 12:22:26 UTC  CROP  P03 P03_c02.jpg scan_box=1420,411,1672,509 size=700x272
2026-12-02 12:23:35 UTC  READINGS  places=3 letters=6 seen_sha256=4374c7aee184b772d505bf36edb10eca2a8380d28724b964fb4a154a71403d43
2026-12-02 12:27:41 UTC  APPLY  places=3 changed=3 page_sha256=c429b4e7c17df27c95dbc3aa18d3e68470754641609fc60180627f6a5e5e61b4 answers_sha256=597d1603a1c07a94ff72558bcfe8ddf28f6be3bfa27c69f9c13e01a31b0d97f4 unknown_commands=0
2026-12-02 12:27:41 UTC  DONE  all conditions hold
2026-12-02 12:38:13 UTC  DONE  all conditions hold
```
