# How the run worked: N34_20_34_204

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_20_34_204

Page: cote 34, scan 204. Written by tools/done.py from out/progress.log, 2026-12-01 18:08:57 UTC.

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
| SENSE | 3 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:42:19 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=6
2026-12-01 17:43:13 UTC  CROP  P03 P03_c01.jpg scan_box=664,514,766,570 size=700x384
2026-12-01 17:43:14 UTC  CROP  P12 P12_c01.jpg scan_box=658,1512,744,1555 size=700x350
2026-12-01 17:43:14 UTC  CROP  P14 P14_c01.jpg scan_box=730,1809,862,1864 size=700x292
2026-12-01 17:43:14 UTC  CROP  P14 P14_c02.jpg scan_box=895,1810,988,1865 size=700x414
2026-12-01 17:43:15 UTC  CROP  P14 P14_c03.jpg scan_box=614,1876,715,1926 size=700x347
2026-12-01 17:43:15 UTC  CROP  P14 P14_c04.jpg scan_box=1229,1876,1332,1933 size=700x387
2026-12-01 17:43:15 UTC  CROP  P17 P17_c01.jpg scan_box=47,1419,225,1663 size=511x700
2026-12-01 17:43:15 UTC  CROP  P17 P17_c02.jpg scan_box=1475,1572,1626,1742 size=622x700
2026-12-01 17:43:59 UTC  READINGS  places=4 letters=4 seen_sha256=484aa5ae4c330218308d8259069f0a435ffc9530be0ae2251b23e44bc4496b98
2026-12-01 17:46:17 UTC  READINGS  places=4 letters=4 seen_sha256=cc969f1edf910a5bb901ad36b2e523329c08bfdc2f4017db924169a5a61248ab
2026-12-01 17:46:17 UTC  APPLY  places=4 changed=4 page_sha256=c76ef65faa39585082c2b8c000d78573d6c833303b58f5673b995f928fbbe179 answers_sha256=796aab97642df9f7c2f9731b3fc32f612e11bd29d04417fd71778ba080b42407 unknown_commands=0
2026-12-01 17:46:17 UTC  DONE  all conditions hold
2026-12-01 18:08:57 UTC  DONE  all conditions hold
```
