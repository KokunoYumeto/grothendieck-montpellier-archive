# How the run worked: Q64_04_64_143

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_04_64_143

Page: cote 64, scan 143. Written by tools/done.py from out/progress.log, 2026-12-02 13:41:12 UTC.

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
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:07:06 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=8
2026-12-02 13:07:55 UTC  CROP  P01 P01_c01.jpg scan_box=1426,304,1566,371 size=700x335
2026-12-02 13:07:55 UTC  CROP  P01 P01_c02.jpg scan_box=698,402,1157,477 size=700x114
2026-12-02 13:07:55 UTC  CROP  P01 P01_c03.jpg scan_box=1334,469,1587,553 size=700x232
2026-12-02 13:07:55 UTC  CROP  P02 P02_c01.jpg scan_box=779,862,984,953 size=700x311
2026-12-02 13:07:56 UTC  CROP  P07 P07_c01.jpg scan_box=384,2186,462,2243 size=700x512
2026-12-02 13:07:56 UTC  CROP  P05 P05_c01.jpg scan_box=370,1893,494,1968 size=700x423
2026-12-02 13:08:35 UTC  READINGS  places=4 letters=8 seen_sha256=e1e71b6b0c7569b11eb22934471b9b2d9b1bab9110ba41318b5f2a91be7c54f0
2026-12-02 13:11:23 UTC  APPLY  places=4 changed=1 page_sha256=b4abe65a69b020bf13e87dbdf0f5fe1d1774ce62ffe9e8f46dcb1c04883478a9 answers_sha256=0c12ca86b8c85fa320facde36a9bb33b8c8f516d6f1d87d5f16b55f853e6003a unknown_commands=0
2026-12-02 13:11:23 UTC  DONE  all conditions hold
2026-12-02 13:41:12 UTC  DONE  all conditions hold
```
