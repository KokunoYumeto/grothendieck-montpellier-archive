# How the run worked: Q10s_03_10_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_03_10_044

Page: cote 10, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 15:48:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:44:01 UTC  PLACES  places=5 pictures=6 his=0 placed_by_map=27
2026-12-02 15:45:14 UTC  CROP  P01 P01_c01.jpg scan_box=325,88,444,154 size=700x388
2026-12-02 15:45:14 UTC  CROP  P14 P14_c01.jpg scan_box=263,641,536,724 size=700x213
2026-12-02 15:45:14 UTC  CROP  P14 P14_c02.jpg scan_box=532,636,909,721 size=700x158
2026-12-02 15:45:14 UTC  CROP  P16 P16_c01.jpg scan_box=237,780,408,847 size=700x274
2026-12-02 15:45:15 UTC  CROP  P17 P17_c01.jpg scan_box=964,777,1140,834 size=700x227
2026-12-02 15:45:15 UTC  CROP  P26 P26_c01.jpg scan_box=185,2027,253,2088 size=700x628
2026-12-02 15:46:04 UTC  READINGS  places=5 letters=6 seen_sha256=8ab8c4c5bd3cf2a88b9ab059bfd130374aaae94d5ac46b4ecdc5a89de9db55d1
2026-12-02 15:47:16 UTC  CROP  X01 X01_c01.jpg scan_box=26,1535,148,1687 size=562x700 on=page.jpg
2026-12-02 15:48:36 UTC  APPLY  places=5 changed=2 page_sha256=5a9980f10d47822911fbc7eb4f4b29ea0dd0724a4c5e359f3232d9febe8569a6 answers_sha256=b1c17a531ed5f5d22e9d9078109487ea6989fc77d14d60162fde986b515ba32f unknown_commands=0
2026-12-02 15:48:36 UTC  DONE  all conditions hold
```
