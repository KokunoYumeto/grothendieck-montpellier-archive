# How the run worked: Q134x3_09_134-3_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x3_09_134-3_065

Page: cote 134-3, scan 65. Written by tools/done.py from out/progress.log, 2026-12-03 15:54:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:49:12 UTC  PLACES  places=4 pictures=6 his=0 placed_by_map=32
2026-12-03 15:50:02 UTC  CROP  P05 P05_c01.jpg scan_box=1164,283,1347,365 size=700x314
2026-12-03 15:50:02 UTC  CROP  P09 P09_c01.jpg scan_box=194,449,365,531 size=700x336
2026-12-03 15:50:02 UTC  CROP  P16 P16_c01.jpg scan_box=1527,971,1681,1031 size=700x273
2026-12-03 15:50:02 UTC  CROP  P18 P18_c01.jpg scan_box=466,1020,541,1083 size=700x588
2026-12-03 15:50:03 UTC  CROP  P28 P28_c01.jpg scan_box=960,2081,1050,2157 size=700x591
2026-12-03 15:51:13 UTC  READINGS  places=4 letters=4 seen_sha256=b31b237dd786eed560e7224b375c14dfd51ecdad9004c6a4f07aa6b85ab6008b
2026-12-03 15:52:16 UTC  CROP  P24 P24_c01.jpg scan_box=734,1296,991,1345 size=700x133
2026-12-03 15:53:15 UTC  CROP  X01 X01_c01.jpg scan_box=3,458,447,906 size=694x700 on=page.jpg
2026-12-03 15:54:35 UTC  APPLY  places=4 changed=4 page_sha256=cc0e3ae3449275146ea57d65dafe260ba338d01072d016efa3673f300fd401ac answers_sha256=1ec879852a63b0ebacc080040b9dfe3f413a921a1089ed7fc79051f27eb1b2f9 unknown_commands=0
2026-12-03 15:54:35 UTC  DONE  all conditions hold
```
