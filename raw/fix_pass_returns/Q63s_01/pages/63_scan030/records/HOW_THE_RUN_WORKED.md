# How the run worked: Q63s_01_63_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63s_01_63_030

Page: cote 63, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 16:01:49 UTC.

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
| a letter | 2 |
| mine | 2 |

| decided by | places |
|---|---|
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:56:12 UTC  PLACES  places=4 pictures=6 his=0 placed_by_map=16
2026-12-02 15:56:52 UTC  CROP  P02 P02_c01.jpg scan_box=561,423,692,504 size=700x433
2026-12-02 15:56:52 UTC  CROP  P03 P03_c01.jpg scan_box=718,425,935,501 size=700x245
2026-12-02 15:56:53 UTC  CROP  P13 P13_c01.jpg scan_box=1334,1635,1513,1699 size=700x250
2026-12-02 15:56:53 UTC  CROP  P17 P17_c01.jpg scan_box=1406,935,1678,1111 size=700x453 on=page.jpg
2026-12-02 15:56:53 UTC  CROP  P02 P02_c02.jpg scan_box=1173,358,1286,423 size=700x403 on=G01
2026-12-02 15:56:53 UTC  CROP  P03 P03_c02.jpg scan_box=338,426,446,491 size=700x421 on=G01
2026-12-02 15:57:44 UTC  READINGS  places=4 letters=6 seen_sha256=466c6cf2ab22ab05f21365c3efa390010379c6edf66248745a83c7fd73761f05
2026-12-02 16:00:40 UTC  APPLY  places=4 changed=2 page_sha256=78f3dd822409eb630c48fcc5c286e9bf3e8d9e2302cdaac4fefb49368a9a1647 answers_sha256=4206736795fe66d83d1ee3a49d4da093cec7f1ce992819bd72c017fc78333943 unknown_commands=0
2026-12-02 16:00:40 UTC  DONE  all conditions hold
2026-12-02 16:01:49 UTC  DONE  all conditions hold
```
