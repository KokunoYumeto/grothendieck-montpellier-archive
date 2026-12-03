# How the run worked: Q47_02_47_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q47_02_47_002

Page: cote 47, scan 2. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:20 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-03 15:24:33 UTC  CROP  P01 P01_c01.jpg scan_box=1579,42,1742,104 size=700x266
2026-12-03 15:25:06 UTC  CROP  X01 X01_c01.jpg scan_box=1327,145,1741,335 size=700x321 on=page.jpg
2026-12-03 15:25:15 UTC  READINGS  places=1 letters=1 seen_sha256=ff182464b6a13e3ef527e2f325a6470206cc3408a7806cc6355f31b402d8abcc
2026-12-03 15:25:50 UTC  CROP  X01 X01_c02.jpg scan_box=1603,153,1706,217 size=700x435 on=page.jpg
2026-12-03 15:26:29 UTC  APPLY  places=1 changed=2 page_sha256=b87f09ac006dea0c1a5bfcbcb240c248d7ae393c8a63613ba824775a2cc3ff84 answers_sha256=dd9be1d117e3b1e561064cb9aa90cbf60d5aa9c7ccc7868e0ee5f7bfd5189040 unknown_commands=0
2026-12-03 15:26:29 UTC  DONE  all conditions hold
2026-12-03 15:27:19 UTC  DONE  all conditions hold
```
