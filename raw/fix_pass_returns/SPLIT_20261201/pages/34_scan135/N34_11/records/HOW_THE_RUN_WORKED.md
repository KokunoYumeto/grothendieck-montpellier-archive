# How the run worked: N34_11_34_135

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_11_34_135

Page: cote 34, scan 135. Written by tools/done.py from out/progress.log, 2026-12-01 18:14:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:44:33 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=5
2026-12-01 17:44:57 UTC  CROP  P02 P02_c01.jpg scan_box=251,82,475,135 size=700x166
2026-12-01 17:44:58 UTC  CROP  P05 P05_c01.jpg scan_box=548,247,903,312 size=700x128
2026-12-01 17:44:58 UTC  CROP  P08 P08_c01.jpg scan_box=541,530,814,604 size=700x190
2026-12-01 17:44:58 UTC  CROP  P08 P08_c02.jpg scan_box=818,529,1063,599 size=700x200
2026-12-01 17:44:59 UTC  CROP  P23 P23_c01.jpg scan_box=647,1846,739,1905 size=700x449
2026-12-01 17:45:13 UTC  READINGS  places=4 letters=7 seen_sha256=d7db1710f800c991dacda3882bff7267ac349d96238e0d80cc900a51cb38c50d
2026-12-01 17:45:58 UTC  APPLY  places=4 changed=4 page_sha256=b995220543c8b255a4d10f704002fecdadbc2bca964d0f6b24fece7bf336b659 answers_sha256=1a322859cac489efd4735397c204f0e5b64e47f7f683365db5f04427a5ef6af4 unknown_commands=0
2026-12-01 17:45:58 UTC  DONE  all conditions hold
2026-12-01 18:14:28 UTC  DONE  all conditions hold
```
