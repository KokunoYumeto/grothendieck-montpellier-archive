# How the run worked: Q9_17_9_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_17_9_022

Page: cote 9, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 13:08:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:38:15 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=11
2026-12-02 12:39:01 UTC  CROP  P04 P04_c01.jpg scan_box=516,725,823,818 size=700x212
2026-12-02 12:39:01 UTC  CROP  P04 P04_c02.jpg scan_box=843,707,1368,808 size=700x135
2026-12-02 12:39:01 UTC  CROP  P05 P05_c01.jpg scan_box=471,932,880,1021 size=700x152
2026-12-02 12:39:01 UTC  CROP  P05 P05_c02.jpg scan_box=987,895,1390,1131 size=700x410
2026-12-02 12:39:02 UTC  CROP  P05 P05_c03.jpg scan_box=1377,1048,1539,1135 size=700x376
2026-12-02 12:39:02 UTC  CROP  P08 P08_c01.jpg scan_box=246,1560,884,1660 size=700x110
2026-12-02 12:39:02 UTC  CROP  P09 P09_c01.jpg scan_box=207,1687,538,1797 size=700x233
2026-12-02 12:39:02 UTC  CROP  P10 P10_c01.jpg scan_box=1166,1628,1499,1724 size=700x202
2026-12-02 12:39:03 UTC  CROP  P11 P11_c01.jpg scan_box=243,1932,454,2032 size=700x332
2026-12-02 12:39:03 UTC  CROP  P11 P11_c02.jpg scan_box=552,1902,777,1997 size=700x296
2026-12-02 12:39:36 UTC  CROP  P05 P05_c04.jpg scan_box=650,957,712,1011 size=700x610
2026-12-02 12:39:59 UTC  READINGS  places=6 letters=12 seen_sha256=34d722f87cc5c8a05e384cad765ec2312a2dc92ca516f8a6d0e2b8b1afb12676
2026-12-02 12:41:26 UTC  CROP  X02 X02_c01.jpg scan_box=479,1790,797,1907 size=700x258 on=G05
2026-12-02 12:42:14 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 12:42:53 UTC  APPLY  places=6 changed=3 page_sha256=f0752ccc272051055982fcda002bc7fbc5c06ebb083482b2b21ca126b38b72d4 answers_sha256=52facb8d2a3c35ef2bc1146166c845039e33e5220fe2f886629a08527e3dc07d unknown_commands=0
2026-12-02 12:42:53 UTC  DONE  all conditions hold
2026-12-02 13:08:34 UTC  DONE  all conditions hold
```
