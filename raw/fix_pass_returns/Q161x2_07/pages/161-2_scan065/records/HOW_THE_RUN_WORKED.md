# How the run worked: Q161x2_07_161-2_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_07_161-2_065

Page: cote 161-2, scan 65. Written by tools/done.py from out/progress.log, 2026-12-02 12:32:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:14:59 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=7
2026-12-02 12:15:56 UTC  CROP  P02 P02_c01.jpg scan_box=288,110,623,293 size=700x382
2026-12-02 12:15:56 UTC  CROP  P02 P02_c02.jpg scan_box=316,313,624,441 size=700x291 on=G02
2026-12-02 12:15:56 UTC  CROP  P03 P03_c01.jpg scan_box=742,181,1150,322 size=700x242
2026-12-02 12:15:56 UTC  CROP  P03 P03_c02.jpg scan_box=766,309,1150,442 size=700x242
2026-12-02 12:15:57 UTC  CROP  P04 P04_c01.jpg scan_box=363,464,441,538 size=700x664
2026-12-02 12:15:57 UTC  CROP  P05 P05_c01.jpg scan_box=415,477,615,538 size=700x214
2026-12-02 12:15:57 UTC  CROP  P06 P06_c01.jpg scan_box=398,581,549,645 size=700x297
2026-12-02 12:15:57 UTC  CROP  P07 P07_c01.jpg scan_box=425,668,528,729 size=700x415
2026-12-02 12:17:24 UTC  CROP  P05 P05_c02.jpg scan_box=415,486,456,525 size=700x666
2026-12-02 12:17:24 UTC  CROP  P03 P03_c03.jpg scan_box=1028,387,1153,444 size=700x319
2026-12-02 12:17:51 UTC  READINGS  places=6 letters=12 seen_sha256=98290be38dc62155c33aa6dc3a6c1698a1ce6c2021200354e3a14eb5e478de6b
2026-12-02 12:18:52 UTC  APPLY  places=6 changed=1 page_sha256=1e6020eb24aef9f8a62edb460ba1dce79f3a8676ed966fdbdb0682a33014b58c answers_sha256=2a11f39f17216b4587080cf1d328e36768ede4a2db2dd71f44ba17a659088e2e unknown_commands=0
2026-12-02 12:18:52 UTC  DONE  all conditions hold
2026-12-02 12:32:08 UTC  DONE  all conditions hold
```
