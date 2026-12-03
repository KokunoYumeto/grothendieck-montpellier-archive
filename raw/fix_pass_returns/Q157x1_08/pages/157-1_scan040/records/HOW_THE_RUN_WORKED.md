# How the run worked: Q157x1_08_157-1_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_08_157-1_040

Page: cote 157-1, scan 40. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:53 UTC.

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
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:53 UTC  PLACES  places=4 pictures=5 his=0 placed_by_map=6
2026-12-03 15:54:59 UTC  CROP  P01 P01_c01.jpg scan_box=252,57,472,146 size=700x283
2026-12-03 15:54:59 UTC  CROP  P03 P03_c01.jpg scan_box=997,272,1171,336 size=700x257
2026-12-03 15:55:00 UTC  CROP  P05 P05_c01.jpg scan_box=615,755,884,1088 size=565x700
2026-12-03 15:55:00 UTC  CROP  P05 P05_c02.jpg scan_box=1315,762,1675,966 size=700x397 on=page.jpg
2026-12-03 15:55:00 UTC  CROP  P06 P06_c01.jpg scan_box=542,1525,920,1708 size=700x339
2026-12-03 15:55:00 UTC  CROP  P06 P06_c02.jpg scan_box=1300,1875,1619,2010 size=700x296
2026-12-03 15:56:00 UTC  READINGS  places=4 letters=4 seen_sha256=3917f597d096c4dc616b9ed5bd9e7b94fa9f0bc489cce3e9e031696611b1b3cf
2026-12-03 15:58:53 UTC  APPLY  places=4 changed=4 page_sha256=26212ade7e12c6ee4f5aee6f7d0669f354e9b7d8c5e07a4f5df71d8758e47d96 answers_sha256=4355e8c0107c7657c80b2a1ca1b653cc3fe1de4c9bb1068ad069831a218805b0 unknown_commands=0
2026-12-03 15:58:53 UTC  DONE  all conditions hold
```
