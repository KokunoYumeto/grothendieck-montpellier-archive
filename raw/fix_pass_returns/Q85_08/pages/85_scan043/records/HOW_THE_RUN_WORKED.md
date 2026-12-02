# How the run worked: Q85_08_85_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_08_85_043

Page: cote 85, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:48:46 UTC  PLACES  places=5 pictures=2 his=0 placed_by_map=6
2026-12-02 11:49:47 UTC  CROP  P01 P01_c01.jpg scan_box=928,21,1233,129 size=700x248
2026-12-02 11:49:48 UTC  CROP  P01 P01_c02.jpg scan_box=562,488,856,576 size=700x210
2026-12-02 11:49:48 UTC  CROP  P01 P01_c03.jpg scan_box=959,727,1287,934 size=700x442
2026-12-02 11:49:48 UTC  CROP  P03 P03_c01.jpg scan_box=1106,1318,1534,1411 size=700x152
2026-12-02 11:49:48 UTC  CROP  P04 P04_c01.jpg scan_box=1348,1426,1519,1490 size=700x262
2026-12-02 11:49:49 UTC  CROP  P05 P05_c01.jpg scan_box=1345,1485,1594,1583 size=700x276
2026-12-02 11:49:49 UTC  CROP  P07 P07_c01.jpg scan_box=25,572,270,798 size=700x646 on=G01
2026-12-02 11:50:31 UTC  READINGS  places=5 letters=10 seen_sha256=70fcb1ca463512e6a009a624854e12c67df831b3d4255d1fd82d49ebbe53a283
2026-12-02 11:51:59 UTC  CROP  X01 X01_c01.jpg scan_box=1356,1590,1595,1717 size=700x372 on=G02
2026-12-02 11:52:58 UTC  APPLY  places=5 changed=4 page_sha256=b2d8fa38b3a04c83b3608989350ec271422394526ceaa0f07ef571422ddb60a4 answers_sha256=2c988cf3ebcd33ce254199b6576f2cbccb3d8898b01f1841ca66435dca54971a unknown_commands=0
2026-12-02 11:52:58 UTC  DONE  all conditions hold
2026-12-02 12:18:08 UTC  DONE  all conditions hold
```
