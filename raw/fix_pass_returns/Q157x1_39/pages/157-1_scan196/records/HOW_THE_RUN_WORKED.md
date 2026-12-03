# How the run worked: Q157x1_39_157-1_196

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_39_157-1_196

Page: cote 157-1, scan 196. Written by tools/done.py from out/progress.log, 2026-12-03 16:05:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:52 UTC  PLACES  places=6 pictures=6 his=0 placed_by_map=15
2026-12-03 15:32:52 UTC  CROP  P04 P04_c01.jpg scan_box=929,727,999,792 size=700x650
2026-12-03 15:32:52 UTC  CROP  P06 P06_c01.jpg scan_box=1234,782,1548,864 size=700x183
2026-12-03 15:32:53 UTC  CROP  P07 P07_c01.jpg scan_box=655,964,809,1044 size=700x364
2026-12-03 15:32:53 UTC  CROP  P08 P08_c01.jpg scan_box=651,1268,820,1353 size=700x352
2026-12-03 15:32:53 UTC  CROP  P09 P09_c01.jpg scan_box=1017,1545,1105,1612 size=700x533
2026-12-03 15:32:54 UTC  CROP  P10 P10_c01.jpg scan_box=836,1625,1360,1731 size=700x142
2026-12-03 15:33:21 UTC  READINGS  places=6 letters=6 seen_sha256=e64f9dc7d6e024daeb776c38fe46d0e260c113f1850d8c497e3c9cfb5be2f3a7
2026-12-03 15:33:53 UTC  CROP  P07 P07_c02.jpg scan_box=926,951,1010,1027 size=700x633
2026-12-03 15:37:04 UTC  APPLY  places=6 changed=2 page_sha256=09f226e11ac14bb5a4e66a38515b1afa975e14dfb2b6faedb141fcd3cea5cc87 answers_sha256=e91c9e06138e7d8428e67dedb73e916a9c0a69ad678a988de9e4fbe53a04474d unknown_commands=0
2026-12-03 15:37:04 UTC  DONE  all conditions hold
2026-12-03 16:05:06 UTC  DONE  all conditions hold
```
