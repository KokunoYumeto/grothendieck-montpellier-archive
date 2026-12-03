# How the run worked: Q80_13_80_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_13_80_024

Page: cote 80, scan 24. Written by tools/done.py from out/progress.log, 2026-12-03 18:24:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:11:54 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=9
2026-12-03 18:12:13 UTC  CROP  P01 P01_c01.jpg scan_box=432,522,541,606 size=700x539 on=G02
2026-12-03 18:12:13 UTC  CROP  P02 P02_c01.jpg scan_box=662,1128,841,1199 size=700x278 on=G03
2026-12-03 18:12:14 UTC  CROP  P04 P04_c01.jpg scan_box=870,1551,1162,1663 size=700x268 on=page.jpg
2026-12-03 18:12:14 UTC  CROP  P06 P06_c01.jpg scan_box=1674,495,2043,584 size=700x169 on=G02
2026-12-03 18:12:14 UTC  CROP  P07 P07_c01.jpg scan_box=1336,606,1616,694 size=700x220 on=G02
2026-12-03 18:12:15 UTC  CROP  P08 P08_c01.jpg scan_box=2033,715,2292,784 size=700x186 on=G02
2026-12-03 18:12:15 UTC  CROP  P09 P09_c01.jpg scan_box=2047,903,2335,1035 size=700x321 on=page.jpg
2026-12-03 18:12:36 UTC  READINGS  places=7 letters=7 seen_sha256=16446253354ff33a7e3642dd94de01901051135fe93b87fc969648204bf71764
2026-12-03 18:13:10 UTC  CROP  P09 P09_c02.jpg scan_box=2175,911,2351,1027 size=700x461 on=page.jpg
2026-12-03 18:13:27 UTC  APPLY  places=7 changed=5 page_sha256=b33432a2f8dc210d260c979a3b17d6a190d9ad06e933e2d5e49121fa35996590 answers_sha256=8757bc7cae9d97dd102cb9a6601f842626462df5547113c94d727a2be7748a12 unknown_commands=0
2026-12-03 18:13:27 UTC  DONE  all conditions hold
2026-12-03 18:24:25 UTC  DONE  all conditions hold
```
