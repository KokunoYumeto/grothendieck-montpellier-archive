# How the run worked: Q23_10_23_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_10_23_074

Page: cote 23, scan 74. Written by tools/done.py from out/progress.log, 2026-12-02 12:21:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:36:50 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=14
2026-12-02 11:37:30 UTC  CROP  P04 P04_c01.jpg scan_box=550,1050,603,1109 size=629x700
2026-12-02 11:37:30 UTC  CROP  P11 P11_c01.jpg scan_box=941,1548,1017,1624 size=700x700
2026-12-02 11:37:30 UTC  CROP  P12 P12_c01.jpg scan_box=298,1550,600,1611 size=700x141
2026-12-02 11:37:30 UTC  CROP  P20 P20_c01.jpg scan_box=16,1619,253,1748 size=700x381 on=G04
2026-12-02 11:38:15 UTC  READINGS  places=4 letters=6 seen_sha256=c18e9484288e827e35cba100860acd39f32bc6c9879a78a084ac51b183fffe77
2026-12-02 11:39:05 UTC  CROP  P12 P12_c02.jpg scan_box=315,1637,466,1706 size=700x320
2026-12-02 11:39:06 UTC  CROP  P16 P16_c01.jpg scan_box=30,800,339,1090 size=700x657 on=page.jpg
2026-12-02 11:40:00 UTC  CROP  X03 X03_c01.jpg scan_box=282,1665,610,1802 size=700x292 on=G04
2026-12-02 11:41:17 UTC  APPLY  places=4 changed=6 page_sha256=889177e8244cb74c54d9f2ab2badc2911e8666d928379ddc126a7676df0705ca answers_sha256=5b6d8911ac483f7c80d7015dfbc3a049f3aa9095e82eeb06814019e96c0ca2c0 unknown_commands=2
2026-12-02 11:41:17 UTC  DONE-NOT-YET  1 missing
2026-12-02 11:41:29 UTC  CROP  X02 X02_c01.jpg scan_box=837,1614,1220,1696 size=700x150 on=G04
2026-12-02 11:41:51 UTC  APPLY  places=4 changed=6 page_sha256=e295f2bfc9d16a194c74e4252b50c4b8cacc0b557707b5cc1abc816b92620b52 answers_sha256=616327124695137adf39896fc65cd08f7ff6376d9c212be88def1c6a7f3838c6 unknown_commands=0
2026-12-02 11:41:52 UTC  DONE  all conditions hold
2026-12-02 12:17:24 UTC  DONE  all conditions hold
2026-12-02 12:21:49 UTC  DONE  all conditions hold
```
