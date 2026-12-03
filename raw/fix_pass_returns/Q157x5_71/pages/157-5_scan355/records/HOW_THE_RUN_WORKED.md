# How the run worked: Q157x5_71_157-5_355

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_71_157-5_355

Page: cote 157-5, scan 355. Written by tools/done.py from out/progress.log, 2026-12-03 18:13:32 UTC.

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
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:09:16 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=14
2026-12-03 18:10:01 UTC  CROP  P01 P01_c01.jpg scan_box=991,75,1106,184 size=700x663
2026-12-03 18:10:01 UTC  CROP  P06 P06_c01.jpg scan_box=208,429,378,523 size=700x387
2026-12-03 18:10:02 UTC  CROP  P08 P08_c01.jpg scan_box=897,369,1325,463 size=700x154
2026-12-03 18:10:02 UTC  CROP  P10 P10_c01.jpg scan_box=1005,876,1371,1018 size=700x272
2026-12-03 18:10:02 UTC  CROP  P13 P13_c01.jpg scan_box=1341,1882,1512,2007 size=700x512
2026-12-03 18:10:02 UTC  CROP  P16 P16_c01.jpg scan_box=17,1752,275,2151 size=453x700 on=G04
2026-12-03 18:10:36 UTC  CROP  P16 P16_c02.jpg scan_box=10,1671,267,2146 size=379x700 on=G04
2026-12-03 18:11:27 UTC  READINGS  places=6 letters=6 seen_sha256=9c51e32f1a575f4272ae16ba3386add0f7f57686e551aef2983e09164fa116ee
2026-12-03 18:12:26 UTC  CROP  X01 X01_c01.jpg scan_box=138,1625,536,1764 size=700x244 on=G04
2026-12-03 18:13:32 UTC  APPLY  places=6 changed=5 page_sha256=a5f7381a331d60891303ba107e6d0fd1eae660f40667c5fc81408ab1136e7232 answers_sha256=3e1588478aafa080308a3333e7b804a83bb82c1249f8564924cc488cbc2b573e unknown_commands=0
2026-12-03 18:13:32 UTC  DONE  all conditions hold
```
