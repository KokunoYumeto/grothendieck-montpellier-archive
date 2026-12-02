# How the run worked: Q93_25_93_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_25_93_084

Page: cote 93, scan 84. Written by tools/done.py from out/progress.log, 2026-12-02 09:32:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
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
2026-12-02 08:54:57 UTC  PLACES  places=4 pictures=1 his=0 placed_by_map=4
2026-12-02 08:55:20 UTC  CROP  P01 P01_c01.jpg scan_box=383,113,755,252 size=700x262
2026-12-02 08:55:20 UTC  CROP  P01 P01_c02.jpg scan_box=835,92,1111,229 size=700x347
2026-12-02 08:55:20 UTC  CROP  P02 P02_c01.jpg scan_box=920,258,1220,334 size=700x177
2026-12-02 08:55:20 UTC  CROP  P03 P03_c01.jpg scan_box=693,313,956,452 size=700x370
2026-12-02 08:55:21 UTC  CROP  P03 P03_c02.jpg scan_box=1000,319,1185,472 size=700x579
2026-12-02 08:55:21 UTC  CROP  P04 P04_c01.jpg scan_box=228,650,500,765 size=700x296
2026-12-02 08:56:02 UTC  READINGS  places=4 letters=8 seen_sha256=b3c1da15deb0ddcfd8d006e58d0bda104fb0287cb1a882389fb7edaf8049f62e
2026-12-02 08:56:34 UTC  CROP  P03 P03_c03.jpg scan_box=774,341,853,412 size=700x629
2026-12-02 08:57:24 UTC  APPLY  places=4 changed=2 page_sha256=8784e702b7ae296a0fa60218e2c3110db8d9e034a244da2380d19bce129abca4 answers_sha256=a9dc92c6f6a21ed8c3dc6137a1957f8cda3bea25221377eadb214bcb4d949f58 unknown_commands=0
2026-12-02 08:57:24 UTC  DONE  all conditions hold
2026-12-02 09:32:47 UTC  DONE  all conditions hold
```
