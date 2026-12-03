# How the run worked: Q157x4_39_157-4_194

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_39_157-4_194

Page: cote 157-4, scan 194. Written by tools/done.py from out/progress.log, 2026-12-03 17:43:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:16:26 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=14
2026-12-03 17:17:25 UTC  CROP  P01 P01_c01.jpg scan_box=817,352,1075,470 size=700x320
2026-12-03 17:17:25 UTC  CROP  P01 P01_c02.jpg scan_box=318,933,722,1071 size=700x239
2026-12-03 17:17:25 UTC  CROP  P04 P04_c01.jpg scan_box=568,1167,799,1256 size=700x270
2026-12-03 17:17:25 UTC  CROP  P09 P09_c01.jpg scan_box=525,1564,703,1684 size=700x472
2026-12-03 17:17:26 UTC  CROP  P11 P11_c01.jpg scan_box=680,1854,1308,1979 size=700x139
2026-12-03 17:17:26 UTC  CROP  P12 P12_c01.jpg scan_box=913,1929,1038,2011 size=700x459
2026-12-03 17:17:26 UTC  CROP  P13 P13_c01.jpg scan_box=680,2123,886,2204 size=700x275
2026-12-03 17:18:36 UTC  READINGS  places=6 letters=6 seen_sha256=1b35415251489c61899610fb40d1d059878394dd9d446d2275cb98618a6d3409
2026-12-03 17:19:23 UTC  CROP  P01 P01_c03.jpg scan_box=245,936,372,1037 size=700x557
2026-12-03 17:20:58 UTC  APPLY  places=6 changed=4 page_sha256=735bb9b017744f3a45499e0db6ae4ff9b664923de5164de4427e18d032bf3b0a answers_sha256=cc0bd43d74282f400a36a75854c6d9fc2e157cc1c23f9c489c71289cbafab258 unknown_commands=0
2026-12-03 17:20:58 UTC  DONE  all conditions hold
2026-12-03 17:43:05 UTC  DONE  all conditions hold
```
