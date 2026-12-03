# How the run worked: Q29_13_29_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_13_29_075

Page: cote 29, scan 75. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| changed, without a close-up | 2 |
| kept, on a close-up | 5 |

Changed without a close-up: X01 (none (G02 x1.00)), X02 (none (G03 x0.84)).

## The log

```
2026-12-03 15:34:06 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=11
2026-12-03 15:34:58 UTC  CROP  P01 P01_c01.jpg scan_box=428,98,527,156 size=700x410
2026-12-03 15:34:59 UTC  CROP  P02 P02_c01.jpg scan_box=743,106,1058,171 size=700x144
2026-12-03 15:34:59 UTC  CROP  P04 P04_c01.jpg scan_box=333,680,751,795 size=700x193
2026-12-03 15:35:00 UTC  CROP  P08 P08_c01.jpg scan_box=1444,1068,1648,1178 size=700x377
2026-12-03 15:35:01 UTC  CROP  P09 P09_c01.jpg scan_box=1370,1573,1662,1703 size=700x312
2026-12-03 15:35:02 UTC  CROP  P10 P10_c01.jpg scan_box=886,1728,1039,1817 size=700x407
2026-12-03 15:35:03 UTC  CROP  P11 P11_c01.jpg scan_box=725,1905,1032,2007 size=700x233
2026-12-03 15:35:04 UTC  CROP  P11 P11_c02.jpg scan_box=749,1991,1040,2089 size=700x236
2026-12-03 15:35:05 UTC  CROP  P12 P12_c01.jpg scan_box=45,803,514,1051 size=700x370 on=page.jpg
2026-12-03 15:35:05 UTC  CROP  P12 P12_c02.jpg scan_box=11,990,461,1249 size=700x403 on=page.jpg
2026-12-03 15:36:08 UTC  CROP  P12 P12_c03.jpg scan_box=11,769,541,1279 size=700x674 on=page.jpg
2026-12-03 15:37:24 UTC  READINGS  places=8 letters=15 seen_sha256=a58598aee8dd522d3850455b2e6976c9c53c1f385de5a92d34ef2ae88888aeba
2026-12-03 15:39:58 UTC  APPLY  places=8 changed=5 page_sha256=4f50bc59c58f30ebfebd6137a26de825fb2410d9505f1d554e194a240f1e55b9 answers_sha256=d4cd4313c5db4b45e4538cafe5023895fa45062df32fe96345d9f5f0ed700ab8 unknown_commands=0
2026-12-03 15:39:58 UTC  DONE  all conditions hold
2026-12-03 15:49:07 UTC  DONE  all conditions hold
```
