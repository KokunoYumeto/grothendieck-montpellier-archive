# How the run worked: Q148s_04_148_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_04_148_054

Page: cote 148, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 15:58:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:55:34 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=17
2026-12-02 15:56:15 UTC  CROP  P01 P01_c01.jpg scan_box=1484,113,1670,191 size=700x294
2026-12-02 15:56:15 UTC  CROP  P09 P09_c01.jpg scan_box=1094,769,1184,836 size=700x521
2026-12-02 15:56:15 UTC  CROP  P10 P10_c01.jpg scan_box=387,886,489,958 size=700x494
2026-12-02 15:56:15 UTC  CROP  P11 P11_c01.jpg scan_box=987,825,1106,937 size=700x659
2026-12-02 15:56:15 UTC  CROP  P12 P12_c01.jpg scan_box=1139,848,1464,930 size=700x177
2026-12-02 15:56:16 UTC  CROP  P04 P04_c01.jpg scan_box=920,386,1034,474 size=700x540
2026-12-02 15:56:16 UTC  CROP  P08 P08_c01.jpg scan_box=1044,662,1442,757 size=700x167
2026-12-02 15:56:51 UTC  READINGS  places=5 letters=9 seen_sha256=cd76fed6ef47d5acf2aed89794df9594baaf972e2c68d7211a01bc593e307fb9
2026-12-02 15:57:41 UTC  CROP  X01 X01_c01.jpg scan_box=373,2131,502,2183 size=700x282 on=G04
2026-12-02 15:58:28 UTC  APPLY  places=5 changed=2 page_sha256=4189da2ca75f9bf2a520dc960c82685ecc417a93935cfd4e1abf87dd041d76a6 answers_sha256=5aa6236b2e1b78a51704214ebbeaa66191c5828c381761a8fb55293060bf1293 unknown_commands=0
2026-12-02 15:58:28 UTC  DONE  all conditions hold
```
