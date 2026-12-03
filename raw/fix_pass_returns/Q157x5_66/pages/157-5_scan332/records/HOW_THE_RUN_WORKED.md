# How the run worked: Q157x5_66_157-5_332

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_66_157-5_332

Page: cote 157-5, scan 332. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:54:29 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=18
2026-12-03 15:55:57 UTC  CROP  P02 P02_c01.jpg scan_box=1381,116,1503,203 size=700x499
2026-12-03 15:55:57 UTC  CROP  P03 P03_c01.jpg scan_box=1321,199,1423,306 size=667x700
2026-12-03 15:55:57 UTC  CROP  P04 P04_c01.jpg scan_box=591,323,769,418 size=700x374
2026-12-03 15:55:57 UTC  CROP  P05 P05_c01.jpg scan_box=1022,298,1121,394 size=700x679
2026-12-03 15:55:57 UTC  CROP  P05 P05_c02.jpg scan_box=1141,297,1431,414 size=700x282
2026-12-03 15:55:58 UTC  CROP  P08 P08_c01.jpg scan_box=613,862,827,942 size=700x262
2026-12-03 15:55:58 UTC  CROP  P14 P14_c01.jpg scan_box=1541,1117,1672,1258 size=650x700
2026-12-03 15:55:58 UTC  CROP  P15 P15_c01.jpg scan_box=185,1330,426,1466 size=700x395
2026-12-03 15:55:58 UTC  CROP  P18 P18_c01.jpg scan_box=923,2174,1171,2317 size=700x404
2026-12-03 15:55:59 UTC  CROP  P19 P19_c01.jpg scan_box=15,1292,411,1492 size=700x354
2026-12-03 15:57:12 UTC  CROP  P14 P14_c02.jpg scan_box=690,737,911,819 size=700x260 on=G02
2026-12-03 15:57:12 UTC  CROP  P05 P05_c03.jpg scan_box=259,782,367,853 size=700x460 on=G02
2026-12-03 15:57:45 UTC  READINGS  places=9 letters=9 seen_sha256=5d07b4d7b45d04332e3a0983a78f25d77bf6250928fdb2e1b8aadd7809e98bf7
2026-12-03 16:00:28 UTC  APPLY  places=9 changed=9 page_sha256=2131ce822b46338fadd00bb04692157de8fbe7f4337816f075afa0bbba11954c answers_sha256=113094893f36a4ec1e39c9da5b268120435beb3fd02930141bd3c918bc433a32 unknown_commands=0
2026-12-03 16:00:28 UTC  DONE  all conditions hold
```
