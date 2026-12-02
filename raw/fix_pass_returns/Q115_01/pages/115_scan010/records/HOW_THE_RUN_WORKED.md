# How the run worked: Q115_01_115_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q115_01_115_010

Page: cote 115, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 19:38:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:37:43 UTC  PLACES  places=3 pictures=1 his=0 placed_by_map=2
2026-12-02 19:37:59 UTC  CROP  P01 P01_c01.jpg scan_box=308,35,563,224 size=700x519
2026-12-02 19:37:59 UTC  CROP  P02 P02_c01.jpg scan_box=947,77,1169,180 size=700x325
2026-12-02 19:38:00 UTC  CROP  P02 P02_c02.jpg scan_box=1324,88,1695,202 size=700x215
2026-12-02 19:38:00 UTC  CROP  P02 P02_c03.jpg scan_box=729,160,1081,288 size=700x255
2026-12-02 19:38:01 UTC  CROP  P02 P02_c04.jpg scan_box=1274,193,1631,312 size=700x233
2026-12-02 19:38:02 UTC  CROP  P03 P03_c01.jpg scan_box=1802,85,2027,180 size=700x296 on=G01
2026-12-02 19:38:29 UTC  READINGS  places=3 letters=5 seen_sha256=700d8974f77d3e029f9a722fcbe0b0112a5c3581cbfaec9a12813e901a4cc4c5
2026-12-02 19:38:53 UTC  APPLY  places=3 changed=0 page_sha256=8efc90fd5bbc78d69a5440850e9cc9e66c09f9440b450b6ba9a5444879002c24 answers_sha256=c1269ffb1f7c9594967e600add5b62014b0954381301a9754a7440dcc8c12828 unknown_commands=0
2026-12-02 19:38:54 UTC  DONE  all conditions hold
```
