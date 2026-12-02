# How the run worked: Q4_07_4_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q4_07_4_002

Page: cote 4, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:32:52 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=14
2026-12-02 11:34:06 UTC  CROP  P03 P03_c01.jpg scan_box=625,558,802,627 size=700x273
2026-12-02 11:34:07 UTC  CROP  P03 P03_c02.jpg scan_box=918,548,1074,647 size=700x444
2026-12-02 11:34:07 UTC  CROP  P04 P04_c01.jpg scan_box=381,639,600,699 size=700x192
2026-12-02 11:34:07 UTC  CROP  P04 P04_c02.jpg scan_box=615,626,823,698 size=700x242
2026-12-02 11:34:07 UTC  CROP  P05 P05_c01.jpg scan_box=277,719,512,800 size=700x241
2026-12-02 11:34:07 UTC  CROP  P05 P05_c02.jpg scan_box=564,723,757,790 size=700x243
2026-12-02 11:34:07 UTC  CROP  P05 P05_c03.jpg scan_box=789,700,1013,791 size=700x284
2026-12-02 11:34:08 UTC  CROP  P10 P10_c01.jpg scan_box=90,1133,307,1239 size=700x342
2026-12-02 11:34:08 UTC  CROP  P10 P10_c02.jpg scan_box=307,1134,566,1232 size=700x265
2026-12-02 11:34:08 UTC  CROP  P10 P10_c03.jpg scan_box=640,1129,876,1229 size=700x297
2026-12-02 11:34:08 UTC  CROP  P12 P12_c01.jpg scan_box=306,1553,387,1598 size=700x389
2026-12-02 11:34:08 UTC  CROP  P13 P13_c01.jpg scan_box=344,1595,438,1631 size=700x268
2026-12-02 11:34:08 UTC  CROP  P14 P14_c01.jpg scan_box=861,1573,945,1630 size=700x475
2026-12-02 11:34:08 UTC  CROP  P15 P15_c01.jpg scan_box=21,688,141,830 size=592x700 on=page.jpg
2026-12-02 11:35:12 UTC  READINGS  places=9 letters=16 seen_sha256=aae82fe77ca631afc324bcced7832a01c997094333741c5f8f7b0db7e2547bb3
2026-12-02 11:35:55 UTC  CROP  P15 P15_c02.jpg scan_box=17,695,237,820 size=700x398 on=G02
2026-12-02 11:38:28 UTC  APPLY  places=9 changed=4 page_sha256=17f479d08340aebb4f0b064d934b19fd515e2b8ce79713db52c9851094115ad0 answers_sha256=fb882b1fb7d76b5b156888d0f3f1be97e8e492354a0afc841d5a994424e08e39 unknown_commands=0
2026-12-02 11:38:28 UTC  DONE  all conditions hold
2026-12-02 12:18:15 UTC  DONE  all conditions hold
```
