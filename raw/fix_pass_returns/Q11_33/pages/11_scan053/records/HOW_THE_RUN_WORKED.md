# How the run worked: Q11_33_11_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_33_11_053

Page: cote 11, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 12:56:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:47:07 UTC  PLACES  places=2 pictures=2 his=0 placed_by_map=4
2026-12-02 12:47:54 UTC  CROP  P01 P01_c01.jpg scan_box=43,35,378,145 size=700x230 on=page.jpg
2026-12-02 12:47:54 UTC  CROP  P03 P03_c01.jpg scan_box=1178,244,1254,326 size=649x700
2026-12-02 12:47:55 UTC  CROP  P03 P03_c02.jpg scan_box=540,438,927,545 size=700x194
2026-12-02 12:47:55 UTC  CROP  P03 P03_c03.jpg scan_box=1210,427,1577,550 size=700x235
2026-12-02 12:47:55 UTC  CROP  P03 P03_c04.jpg scan_box=595,575,1001,655 size=700x138
2026-12-02 12:48:32 UTC  READINGS  places=2 letters=4 seen_sha256=f2fd73615e424444839ddfcaec2c7ce49c1d36c748f6e64e3e896f553b292f2f
2026-12-02 12:50:19 UTC  APPLY  places=2 changed=1 page_sha256=5a6e70d335a48478d1edf835f28f41debfa3c60696a2fb39e28f945572397e84 answers_sha256=f6b466f6af9f89ebe87f28c8298eae9677695cff959ea7d38927e6d0e8d84ff7 unknown_commands=0
2026-12-02 12:50:19 UTC  DONE  all conditions hold
2026-12-02 12:56:01 UTC  DONE  all conditions hold
```
