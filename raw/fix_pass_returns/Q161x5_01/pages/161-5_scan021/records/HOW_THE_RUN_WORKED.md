# How the run worked: Q161x5_01_161-5_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x5_01_161-5_021

Page: cote 161-5, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 19:42:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:37:12 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=16
2026-12-02 19:37:46 UTC  CROP  P01 P01_c01.jpg scan_box=610,237,677,280 size=700x449 on=G01
2026-12-02 19:37:47 UTC  CROP  P05 P05_c01.jpg scan_box=701,412,750,457 size=700x643
2026-12-02 19:37:48 UTC  CROP  P06 P06_c01.jpg scan_box=324,450,374,493 size=700x602
2026-12-02 19:37:49 UTC  CROP  P08 P08_c01.jpg scan_box=277,484,324,527 size=700x640
2026-12-02 19:37:50 UTC  CROP  P12 P12_c01.jpg scan_box=638,667,690,715 size=700x646
2026-12-02 19:37:51 UTC  CROP  P13 P13_c01.jpg scan_box=969,667,1040,715 size=700x473
2026-12-02 19:37:51 UTC  CROP  P18 P18_c01.jpg scan_box=1041,647,1223,767 size=700x462 on=G02
2026-12-02 19:37:52 UTC  CROP  P18 P18_c02.jpg scan_box=929,760,1246,940 size=700x397 on=G03
2026-12-02 19:38:21 UTC  READINGS  places=6 letters=7 seen_sha256=3e2be0fe6e29719e692fcc40f09049a63b4cb329261d7d9607ec729569fdcc2f
2026-12-02 19:41:53 UTC  APPLY  places=6 changed=5 page_sha256=f8c8b03f2f83c2eb54b5bcc3caa11c277e5ae586db150c964a6d065c632a2af2 answers_sha256=c86c8323fc61de4b584d441dc5a82b09f3d3875eab25e33f2dfaf9cfcd0220a8 unknown_commands=4
2026-12-02 19:41:53 UTC  DONE  all conditions hold
2026-12-02 19:42:20 UTC  APPLY  places=6 changed=6 page_sha256=11bf869c61254f64715a4c5caa182b8aa996a481de1611ba6880a593bdaf25f4 answers_sha256=db5242fa161cbeb1b5b696c13580712fb26f11ca399e16e71e0f8349c6b90480 unknown_commands=0
2026-12-02 19:42:20 UTC  DONE  all conditions hold
2026-12-02 19:42:56 UTC  DONE  all conditions hold
```
