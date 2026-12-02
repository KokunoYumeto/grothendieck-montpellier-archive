# How the run worked: Q160_04_160_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q160_04_160_017

Page: cote 160, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 13:41:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:57:12 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=7
2026-12-02 12:58:18 UTC  CROP  P01 P01_c01.jpg scan_box=530,45,674,145 size=700x486
2026-12-02 12:58:18 UTC  CROP  P01 P01_c02.jpg scan_box=810,58,990,193 size=700x525
2026-12-02 12:58:19 UTC  CROP  P01 P01_c03.jpg scan_box=1190,59,1403,209 size=700x493
2026-12-02 12:58:19 UTC  CROP  P02 P02_c01.jpg scan_box=497,309,948,529 size=700x341
2026-12-02 12:58:20 UTC  CROP  P04 P04_c01.jpg scan_box=1073,535,1223,613 size=700x364
2026-12-02 12:58:21 UTC  CROP  P05 P05_c01.jpg scan_box=309,685,685,825 size=700x261
2026-12-02 12:58:22 UTC  CROP  P06 P06_c01.jpg scan_box=1047,674,1178,747 size=700x390
2026-12-02 12:58:23 UTC  CROP  P07 P07_c01.jpg scan_box=28,1317,595,1549 size=700x286
2026-12-02 12:58:24 UTC  CROP  P07 P07_c02.jpg scan_box=1019,1363,1572,1651 size=700x365
2026-12-02 12:58:26 UTC  CROP  P07 P07_c03.jpg scan_box=29,881,518,1187 size=700x438
2026-12-02 12:58:27 UTC  CROP  P07 P07_c04.jpg scan_box=995,878,1295,998 size=700x280
2026-12-02 12:59:36 UTC  READINGS  places=7 letters=14 seen_sha256=e868abc76d62cc3b80733a01375cb66cbab3ad4afcf0117f3f62540ad5d917a9
2026-12-02 13:03:01 UTC  APPLY  places=7 changed=4 page_sha256=9ebe17b72e6917eacd78fec26a8d5064c08f57f6a56a9c953c739ddf2bcd7248 answers_sha256=767864756e8f0cefddcb173c457add785f4a332418e059c3ff02ef3df79593f7 unknown_commands=0
2026-12-02 13:03:01 UTC  DONE  all conditions hold
2026-12-02 13:41:33 UTC  DONE  all conditions hold
```
