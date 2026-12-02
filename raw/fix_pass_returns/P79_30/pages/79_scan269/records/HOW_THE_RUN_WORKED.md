# How the run worked: P79_30_79_269

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_30_79_269

Page: cote 79, scan 269. Written by tools/done.py from out/progress.log, 2026-12-02 08:31:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:44:12 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=21
2026-12-02 07:58:28 UTC  CROP  P01 P01_c01.jpg scan_box=676,17,898,152 size=700x426
2026-12-02 07:58:28 UTC  CROP  P02 P02_c01.jpg scan_box=762,496,1139,606 size=700x204
2026-12-02 07:58:28 UTC  CROP  P02 P02_c02.jpg scan_box=929,618,1371,743 size=700x198
2026-12-02 07:58:28 UTC  CROP  P02 P02_c03.jpg scan_box=353,611,748,696 size=700x151
2026-12-02 07:58:28 UTC  CROP  P03 P03_c01.jpg scan_box=1222,809,1640,959 size=700x251
2026-12-02 07:58:28 UTC  CROP  P04 P04_c01.jpg scan_box=1515,943,1665,1026 size=700x387
2026-12-02 07:58:28 UTC  CROP  P08 P08_c01.jpg scan_box=1484,1040,1638,1097 size=700x259
2026-12-02 07:58:29 UTC  CROP  P11 P11_c01.jpg scan_box=1242,1131,1341,1181 size=700x354
2026-12-02 07:58:29 UTC  CROP  P14 P14_c01.jpg scan_box=620,1476,1063,1643 size=700x264
2026-12-02 07:58:29 UTC  CROP  P14 P14_c02.jpg scan_box=1059,1458,1396,1725 size=700x555
2026-12-02 07:58:29 UTC  CROP  P14 P14_c03.jpg scan_box=289,1508,458,1621 size=700x468
2026-12-02 07:58:29 UTC  CROP  P14 P14_c04.jpg scan_box=1408,1454,1666,1605 size=700x410
2026-12-02 07:58:29 UTC  CROP  P15 P15_c01.jpg scan_box=320,1760,646,1862 size=700x219
2026-12-02 07:58:29 UTC  CROP  P17 P17_c01.jpg scan_box=317,1926,508,2027 size=700x370
2026-12-02 07:58:30 UTC  CROP  P20 P20_c01.jpg scan_box=750,1980,828,2058 size=700x700
2026-12-02 07:58:30 UTC  CROP  P21 P21_c01.jpg scan_box=911,2046,1037,2136 size=700x500
2026-12-02 08:00:37 UTC  READINGS  places=11 letters=22 seen_sha256=4fc5212d4cc171657d47b6b6c6bdbd28eccefd0e0ee20d7766fc271260cc1a5b
2026-12-02 08:03:24 UTC  APPLY  places=11 changed=6 page_sha256=cd0d6f7fa16f2ce71573e0a8aa1368b3c8d8afd6d30b681e158d98361370c664 answers_sha256=f433bb8fbea550608142f4cfb2ae20273252e783c0f41826379f16d4882f9a44 unknown_commands=0
2026-12-02 08:03:24 UTC  DONE  all conditions hold
2026-12-02 08:31:02 UTC  DONE  all conditions hold
```
