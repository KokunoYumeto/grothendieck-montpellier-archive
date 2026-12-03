# How the run worked: Q157x4_66_157-4_329

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_66_157-4_329

Page: cote 157-4, scan 329. Written by tools/done.py from out/progress.log, 2026-12-03 15:44:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 6 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:39 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=23
2026-12-03 15:38:53 UTC  CROP  P01 P01_c01.jpg scan_box=320,99,495,169 size=700x280
2026-12-03 15:38:54 UTC  CROP  P02 P02_c01.jpg scan_box=661,84,788,177 size=700x513
2026-12-03 15:38:54 UTC  CROP  P03 P03_c01.jpg scan_box=644,176,999,263 size=700x172
2026-12-03 15:38:54 UTC  CROP  P04 P04_c01.jpg scan_box=1180,129,1373,209 size=700x290
2026-12-03 15:38:55 UTC  CROP  P05 P05_c01.jpg scan_box=621,233,1015,350 size=700x208
2026-12-03 15:38:55 UTC  CROP  P08 P08_c01.jpg scan_box=1153,499,1376,632 size=700x417
2026-12-03 15:38:56 UTC  CROP  P09 P09_c01.jpg scan_box=1257,671,1385,737 size=700x361
2026-12-03 15:38:56 UTC  CROP  P10 P10_c01.jpg scan_box=752,772,873,853 size=700x469
2026-12-03 15:38:56 UTC  CROP  P11 P11_c01.jpg scan_box=1344,745,1608,850 size=700x278
2026-12-03 15:38:56 UTC  CROP  P17 P17_c01.jpg scan_box=764,1285,1170,1420 size=700x233
2026-12-03 15:38:57 UTC  CROP  P17 P17_c02.jpg scan_box=1170,1265,1449,1411 size=700x366
2026-12-03 15:38:57 UTC  CROP  P18 P18_c01.jpg scan_box=733,1497,943,1682 size=700x617
2026-12-03 15:38:57 UTC  CROP  P19 P19_c01.jpg scan_box=1162,1658,1401,1755 size=700x284
2026-12-03 15:38:57 UTC  CROP  P22 P22_c01.jpg scan_box=574,2074,797,2177 size=700x323
2026-12-03 15:38:58 UTC  CROP  P23 P23_c01.jpg scan_box=423,2162,642,2258 size=700x307
2026-12-03 15:41:00 UTC  READINGS  places=14 letters=14 seen_sha256=7f6c01684b2a9cd7285c089fb8f2574df47a9c40d43b96a4ff63518fa7c6a212
2026-12-03 15:42:40 UTC  CROP  X01 X01_c01.jpg scan_box=278,177,483,267 size=700x307 on=G01
2026-12-03 15:42:41 UTC  CROP  P24 P24_c01.jpg scan_box=11,1139,741,1733 size=700x570 on=page.jpg
2026-12-03 15:44:30 UTC  APPLY  places=14 changed=9 page_sha256=f35562583657ec639c75493a390eef4b93d0f6cc46ec11ba0d355ff0670f0347 answers_sha256=ac74408ae97e9617bed17e5c7dff79bc87f402aed2320f0f0766f019098748c1 unknown_commands=0
2026-12-03 15:44:31 UTC  DONE  all conditions hold
```
