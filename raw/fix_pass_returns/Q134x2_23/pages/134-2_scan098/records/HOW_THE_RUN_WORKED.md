# How the run worked: Q134x2_23_134-2_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_23_134-2_098

Page: cote 134-2, scan 98. Written by tools/done.py from out/progress.log, 2026-12-02 19:36:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:35:41 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=2
2026-12-02 19:35:52 UTC  CROP  P02 P02_c01.jpg scan_box=1238,285,1322,334 size=700x408
2026-12-02 19:35:58 UTC  READINGS  places=1 letters=1 seen_sha256=089e8f13124cd54816e6989716ae21ecc0494accb6316c8767eaaf3199ab7bfd
2026-12-02 19:36:10 UTC  APPLY  places=1 changed=1 page_sha256=ef2ccc7794cbc5ddd1a216d0d3d4ad27aa8711b04cfafdab7965f96851b95571 answers_sha256=64cfec7794dd87616faea6c241198ce47230b36df193ba0e154aa18d157d275d unknown_commands=0
2026-12-02 19:36:11 UTC  DONE  all conditions hold
```
