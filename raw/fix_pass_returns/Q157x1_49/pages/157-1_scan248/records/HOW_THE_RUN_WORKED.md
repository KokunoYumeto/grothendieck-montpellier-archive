# How the run worked: Q157x1_49_157-1_248

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_49_157-1_248

Page: cote 157-1, scan 248. Written by tools/done.py from out/progress.log, 2026-12-03 21:30:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 21:13:56 UTC  PLACES  places=5 pictures=6 his=0 placed_by_map=13
2026-12-03 21:15:00 UTC  CROP  P01 P01_c01.jpg scan_box=844,303,1068,386 size=700x259
2026-12-03 21:15:00 UTC  CROP  P02 P02_c01.jpg scan_box=1085,423,1673,539 size=700x138
2026-12-03 21:15:00 UTC  CROP  P02 P02_c02.jpg scan_box=1344,534,1650,680 size=700x334
2026-12-03 21:15:00 UTC  CROP  P05 P05_c01.jpg scan_box=724,926,948,1020 size=700x294
2026-12-03 21:15:00 UTC  CROP  P05 P05_c02.jpg scan_box=663,1031,951,1111 size=700x194
2026-12-03 21:15:01 UTC  CROP  P06 P06_c01.jpg scan_box=769,1189,1030,1348 size=700x426
2026-12-03 21:15:01 UTC  CROP  P07 P07_c01.jpg scan_box=220,1377,383,1466 size=700x382
2026-12-03 21:15:56 UTC  READINGS  places=5 letters=5 seen_sha256=04aad0cc56cb35900bb7f1f510b06c4f43eef0e3aae308afe608355e814100e0
2026-12-03 21:16:58 UTC  CROP  P09 P09_c01.jpg scan_box=774,1877,1260,1965 size=700x127
2026-12-03 21:17:44 UTC  CROP  X01 X01_c01.jpg scan_box=783,1877,962,1947 size=700x274 on=G05
2026-12-03 21:18:25 UTC  APPLY  places=5 changed=5 page_sha256=9a1d3ab2945414a7ff180c3ef9ce184b57e6a1d434c67bc5a05424f3a58e96b2 answers_sha256=fe862f0de69f1ccc06801a9f4f510e0e414c44aecb160e268be3f3f9e03d5ebd unknown_commands=0
2026-12-03 21:18:25 UTC  DONE  all conditions hold
2026-12-03 21:30:13 UTC  DONE  all conditions hold
```
