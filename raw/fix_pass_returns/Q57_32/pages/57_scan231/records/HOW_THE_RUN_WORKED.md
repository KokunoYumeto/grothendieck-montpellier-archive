# How the run worked: Q57_32_57_231

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_32_57_231

Page: cote 57, scan 231. Written by tools/done.py from out/progress.log, 2026-12-03 18:22:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:20:41 UTC  PLACES  places=7 pictures=7 his=0 placed_by_map=27
2026-12-03 18:21:03 UTC  CROP  P03 P03_c01.jpg scan_box=383,379,653,441 size=700x161
2026-12-03 18:21:03 UTC  CROP  P04 P04_c01.jpg scan_box=1064,595,1163,653 size=700x410
2026-12-03 18:21:03 UTC  CROP  P10 P10_c01.jpg scan_box=1075,738,1131,801 size=622x700
2026-12-03 18:21:03 UTC  CROP  P11 P11_c01.jpg scan_box=320,778,373,861 size=447x700
2026-12-03 18:21:03 UTC  CROP  P12 P12_c01.jpg scan_box=854,808,996,868 size=700x296
2026-12-03 18:21:04 UTC  CROP  P19 P19_c01.jpg scan_box=1242,1168,1321,1228 size=700x532
2026-12-03 18:21:04 UTC  CROP  P20 P20_c01.jpg scan_box=1459,1308,1527,1379 size=670x700
2026-12-03 18:21:49 UTC  READINGS  places=7 letters=14 seen_sha256=52d62f9c7ec8fb9bcd8b3eb13a3beee2c423b1cbdcec71652fe39bd524fbe363
2026-12-03 18:22:54 UTC  APPLY  places=7 changed=3 page_sha256=4f1256d170824bc96ab621c8a75f9da527b92f968529fba01e998d002c428de8 answers_sha256=4cfe7dddf025f382a7a765fee10255054ef5e130958cbf032eaff6dc068730d6 unknown_commands=0
2026-12-03 18:22:54 UTC  DONE  all conditions hold
```
