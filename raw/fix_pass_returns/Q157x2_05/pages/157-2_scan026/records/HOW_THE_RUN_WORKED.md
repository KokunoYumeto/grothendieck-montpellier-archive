# How the run worked: Q157x2_05_157-2_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_05_157-2_026

Page: cote 157-2, scan 26. Written by tools/done.py from out/progress.log, 2026-12-03 18:57:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| changed, without a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: X01 (none (G01 x0.91)), X02 (none (G03 x0.77)).

## The log

```
2026-12-03 18:50:27 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=15
2026-12-03 18:51:22 UTC  CROP  P01 P01_c01.jpg scan_box=671,205,962,365 size=700x385
2026-12-03 18:51:22 UTC  CROP  P01 P01_c02.jpg scan_box=944,183,1207,379 size=700x522
2026-12-03 18:51:23 UTC  CROP  P01 P01_c03.jpg scan_box=1202,225,1660,382 size=700x240
2026-12-03 18:51:23 UTC  CROP  P03 P03_c01.jpg scan_box=532,675,926,782 size=700x190
2026-12-03 18:51:23 UTC  CROP  P03 P03_c02.jpg scan_box=954,638,1350,803 size=700x292
2026-12-03 18:51:23 UTC  CROP  P03 P03_c03.jpg scan_box=870,764,1413,960 size=700x253
2026-12-03 18:51:23 UTC  CROP  P05 P05_c01.jpg scan_box=1133,966,1305,1055 size=700x362
2026-12-03 18:51:23 UTC  CROP  P10 P10_c01.jpg scan_box=229,1594,532,1708 size=700x263
2026-12-03 18:51:24 UTC  CROP  P14 P14_c01.jpg scan_box=1065,1913,1427,2030 size=700x226
2026-12-03 18:51:24 UTC  CROP  P15 P15_c01.jpg scan_box=671,2140,1068,2306 size=700x293
2026-12-03 18:52:14 UTC  CROP  P03 P03_c04.jpg scan_box=1269,906,1346,961 size=700x500
2026-12-03 18:52:43 UTC  READINGS  places=6 letters=6 seen_sha256=8c7e116d74f114c2b66c979557b88517e57b81ca1375ad97b9d8bcc3aaa1f130
2026-12-03 18:56:57 UTC  APPLY  places=6 changed=7 page_sha256=7f76493a479f9dc3c2d3d71b8b1e261f4a309cdeda62ca8d1f3d5cf08990d3e5 answers_sha256=4fbcd8e768f263efb54f6f21f6b9c45c29ec6a6b1c6f670b9497df4f679c2dc2 unknown_commands=0
2026-12-03 18:56:57 UTC  DONE  all conditions hold
2026-12-03 18:57:26 UTC  DONE  all conditions hold
```
