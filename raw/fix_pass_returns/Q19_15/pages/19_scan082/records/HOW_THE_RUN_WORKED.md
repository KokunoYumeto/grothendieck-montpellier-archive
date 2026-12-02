# How the run worked: Q19_15_19_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_15_19_082

Page: cote 19, scan 82. Written by tools/done.py from out/progress.log, 2026-12-02 13:04:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:20:09 UTC  PLACES  places=7 pictures=1 his=0 placed_by_map=10
2026-12-02 12:21:03 UTC  CROP  P01 P01_c01.jpg scan_box=436,93,538,149 size=700x384
2026-12-02 12:21:03 UTC  CROP  P02 P02_c01.jpg scan_box=524,204,604,259 size=700x481
2026-12-02 12:21:04 UTC  CROP  P03 P03_c01.jpg scan_box=708,176,1108,252 size=700x133
2026-12-02 12:21:04 UTC  CROP  P04 P04_c01.jpg scan_box=377,360,492,482 size=660x700
2026-12-02 12:21:04 UTC  CROP  P06 P06_c01.jpg scan_box=250,588,491,740 size=700x441
2026-12-02 12:21:04 UTC  CROP  P07 P07_c01.jpg scan_box=633,582,831,703 size=700x428
2026-12-02 12:21:04 UTC  CROP  P10 P10_c01.jpg scan_box=1503,558,1556,697 size=267x700
2026-12-02 12:21:28 UTC  CROP  P10 P10_c02.jpg scan_box=1512,532,1616,654 size=597x700 on=page.jpg
2026-12-02 12:22:00 UTC  READINGS  places=7 letters=14 seen_sha256=a31dfcb4edb293fe98b12b09303ec74f1a06bd0072d70db51ad4de1cfec0d0cb
2026-12-02 12:22:35 UTC  CROP  P01 P01_c02.jpg scan_box=576,77,727,160 size=700x385
2026-12-02 12:23:46 UTC  APPLY  places=7 changed=5 page_sha256=0d0638539e9e6fe7e00f7371f6c354c4155777bb8c7c6edc90214315c57f9636 answers_sha256=42f890be4b3fe8f0198ee4924cce10cf7aade0f979158d03f8d0b749df44b588 unknown_commands=0
2026-12-02 12:23:46 UTC  DONE  all conditions hold
2026-12-02 12:56:54 UTC  DONE  all conditions hold
2026-12-02 13:04:30 UTC  DONE  all conditions hold
```
