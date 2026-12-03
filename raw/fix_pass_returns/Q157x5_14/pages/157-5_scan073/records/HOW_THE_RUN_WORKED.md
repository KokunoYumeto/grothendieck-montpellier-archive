# How the run worked: Q157x5_14_157-5_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_14_157-5_073

Page: cote 157-5, scan 73. Written by tools/done.py from out/progress.log, 2026-12-03 20:47:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 4 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:44:29 UTC  PLACES  places=4 pictures=5 his=0 placed_by_map=11
2026-12-03 20:44:38 UTC  CROP  P02 P02_c01.jpg scan_box=753,209,1102,286 size=700x154
2026-12-03 20:44:38 UTC  CROP  P06 P06_c01.jpg scan_box=950,829,1216,934 size=700x276
2026-12-03 20:44:38 UTC  CROP  P06 P06_c02.jpg scan_box=1248,832,1679,936 size=700x169
2026-12-03 20:44:38 UTC  CROP  P08 P08_c01.jpg scan_box=927,1232,1128,1448 size=651x700
2026-12-03 20:44:38 UTC  CROP  P08 P08_c02.jpg scan_box=680,1348,950,1547 size=700x516
2026-12-03 20:44:38 UTC  CROP  P08 P08_c03.jpg scan_box=720,1535,981,1694 size=700x426
2026-12-03 20:44:38 UTC  CROP  P08 P08_c04.jpg scan_box=723,1639,992,1788 size=700x388
2026-12-03 20:44:38 UTC  CROP  P10 P10_c01.jpg scan_box=295,2144,640,2246 size=700x207
2026-12-03 20:44:50 UTC  READINGS  places=4 letters=4 seen_sha256=45b43666b4634ebe6fbb476319ca16a8ed80c32a8178ee489ec0bb959dc0635a
2026-12-03 20:45:11 UTC  APPLY  places=4 changed=4 page_sha256=9fe06954283348b3e6f9e9eb5b7e6fc2e92c48f077eae7e9316fc0ab3f3656e2 answers_sha256=cbef996ad189c3cba107b4b213696c26a49703ce6b7331a5cb0fe9abd7ccb2ff unknown_commands=0
2026-12-03 20:45:11 UTC  DONE  all conditions hold
2026-12-03 20:47:10 UTC  DONE  all conditions hold
```
