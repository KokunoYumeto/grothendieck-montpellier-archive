# How the run worked: Q157x2_78_157-2_388

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_78_157-2_388

Page: cote 157-2, scan 388. Written by tools/done.py from out/progress.log, 2026-12-03 16:22:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:13 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=13
2026-12-03 15:54:25 UTC  CROP  P03 P03_c01.jpg scan_box=775,433,1233,544 size=700x170
2026-12-03 15:54:25 UTC  CROP  P07 P07_c01.jpg scan_box=898,968,1071,1050 size=700x332
2026-12-03 15:54:25 UTC  CROP  P09 P09_c01.jpg scan_box=1050,1561,1156,1646 size=700x561
2026-12-03 15:54:26 UTC  CROP  P10 P10_c01.jpg scan_box=718,1747,862,1828 size=700x394
2026-12-03 15:54:26 UTC  CROP  P12 P12_c01.jpg scan_box=275,2219,525,2296 size=700x216
2026-12-03 15:54:26 UTC  CROP  P13 P13_c01.jpg scan_box=1446,2199,1600,2300 size=700x459
2026-12-03 15:55:32 UTC  READINGS  places=6 letters=6 seen_sha256=7cfd776e7342b61d0e547e08b2fe748d8b0305ff5cad7e29ed7beaf6841e4d5c
2026-12-03 15:56:50 UTC  CROP  P07 P07_c02.jpg scan_box=795,994,929,1042 size=700x251
2026-12-03 15:58:08 UTC  APPLY  places=6 changed=6 page_sha256=e2a751e9da63fd56f8391b1fef203d313673c8ea350bd5022d9ac5662fc81c5d answers_sha256=dcfeecd2ee6bcbab939e8a8d426d3d842a7ee5cfd852303a762d63ff14bb1946 unknown_commands=0
2026-12-03 15:58:08 UTC  DONE  all conditions hold
2026-12-03 16:06:09 UTC  APPLY  places=6 changed=6 page_sha256=f1304baac8aceb305d622f770926109682451a6ac85abcf17a21f3edad8945f4 answers_sha256=a4ff70af566ae164ff64a6ba5bb0e0e8fc59231d5af4730c5994fc8a567e6c4b unknown_commands=0
2026-12-03 16:06:09 UTC  DONE  all conditions hold
2026-12-03 16:22:54 UTC  DONE  all conditions hold
```
