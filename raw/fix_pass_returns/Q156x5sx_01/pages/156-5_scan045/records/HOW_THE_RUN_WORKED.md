# How the run worked: Q156x5sx_01_156-5_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5sx_01_156-5_045

Page: cote 156-5, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 15:52:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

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
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:46:41 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 15:48:27 UTC  CROP  P02 P02_c01.jpg scan_box=401,337,867,481 size=700x216
2026-12-02 15:48:27 UTC  CROP  X01 X01_c01.jpg scan_box=1143,311,1380,412 size=700x298 on=G01
2026-12-02 15:49:26 UTC  READINGS  places=1 letters=2 seen_sha256=f5202a88e681020b47a96f2ade042689d317992ba293212027f32e9037afec03
2026-12-02 15:51:37 UTC  CROP  X01 X01_c02.jpg scan_box=814,853,950,925 size=700x371 on=page.jpg
2026-12-02 15:51:38 UTC  CROP  X02 X02_c01.jpg scan_box=1241,1861,1469,1957 size=700x295 on=page.jpg
2026-12-02 15:52:34 UTC  APPLY  places=1 changed=3 page_sha256=6ad2636af18de39df1271e959e275305f57541980b2b09e953a21b44cbbf318b answers_sha256=8877d3b87be8d3ae6faaf36491b22cb6fc6d065f62bdeaebc463503df8c205f8 unknown_commands=0
2026-12-02 15:52:35 UTC  DONE  all conditions hold
```
