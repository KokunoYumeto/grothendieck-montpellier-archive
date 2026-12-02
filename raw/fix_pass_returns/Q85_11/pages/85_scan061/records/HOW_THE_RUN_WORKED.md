# How the run worked: Q85_11_85_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_11_85_061

Page: cote 85, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 12:47:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:30:28 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=10
2026-12-02 12:31:08 UTC  CROP  P01 P01_c01.jpg scan_box=704,98,786,183 size=675x700
2026-12-02 12:31:08 UTC  CROP  P02 P02_c01.jpg scan_box=763,42,956,158 size=700x421
2026-12-02 12:31:08 UTC  CROP  P09 P09_c01.jpg scan_box=646,460,1184,594 size=700x174
2026-12-02 12:31:08 UTC  CROP  P09 P09_c02.jpg scan_box=1126,432,1532,592 size=700x276
2026-12-02 12:31:08 UTC  CROP  P09 P09_c03.jpg scan_box=368,597,837,679 size=700x122
2026-12-02 12:31:09 UTC  CROP  P10 P10_c01.jpg scan_box=771,655,1035,724 size=700x183
2026-12-02 12:32:01 UTC  READINGS  places=4 letters=7 seen_sha256=7c1e3a53676104141cac75a4fb51d8d9a6f21a6e5e603cafca5812a4053f2df7
2026-12-02 12:33:08 UTC  APPLY  places=4 changed=3 page_sha256=6487b6be2f2c80261d6bfd6e5a6af47374d9220d092419cee95f70105b3b400b answers_sha256=0187497e11ff909e87c5ebbac45f18b659ef9d24fdaa670a4c4445b2a39bb864 unknown_commands=0
2026-12-02 12:33:09 UTC  DONE  all conditions hold
2026-12-02 12:47:59 UTC  DONE  all conditions hold
```
