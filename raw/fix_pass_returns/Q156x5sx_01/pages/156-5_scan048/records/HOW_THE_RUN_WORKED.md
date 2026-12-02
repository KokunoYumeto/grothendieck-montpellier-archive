# How the run worked: Q156x5sx_01_156-5_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5sx_01_156-5_048

Page: cote 156-5, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 16:02:06 UTC.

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
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:58:58 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 15:59:48 UTC  CROP  P06 P06_c01.jpg scan_box=1130,694,1384,787 size=700x256
2026-12-02 15:59:48 UTC  CROP  P06 P06_c02.jpg scan_box=682,651,838,720 size=700x310
2026-12-02 15:59:48 UTC  CROP  P06 P06_c03.jpg scan_box=512,727,725,800 size=700x240
2026-12-02 16:00:55 UTC  READINGS  places=1 letters=2 seen_sha256=4dd6da0a1a1a603986675d9e5e17a460cf10671386fc449294bdc80c4c789842
2026-12-02 16:01:55 UTC  APPLY  places=1 changed=1 page_sha256=a41a6677dd9fca4d529c5fa05ed823eee4fd4fcfb08b772a00eb1235a7b37cd3 answers_sha256=c9136b1e4231483c992e769df849a2e28a262b290c07f73da30f3beed8e09c5c unknown_commands=1
2026-12-02 16:02:06 UTC  APPLY  places=1 changed=1 page_sha256=046e6f49d38131c1ed5763222dc75001a639d6107b16f5954cda3d2c56fa32b3 answers_sha256=9e4f02ba2178fe812c2bfed44bff25b7747f4442e9ed423b5aa8e3b0e62428fc unknown_commands=0
2026-12-02 16:02:06 UTC  DONE  all conditions hold
```
