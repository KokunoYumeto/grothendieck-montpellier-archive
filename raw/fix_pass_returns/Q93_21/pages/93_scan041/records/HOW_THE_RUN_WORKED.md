# How the run worked: Q93_21_93_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_21_93_041

Page: cote 93, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 14:19:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:23:22 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=15
2026-12-02 13:24:14 UTC  CROP  P01 P01_c01.jpg scan_box=542,25,642,95 size=700x490
2026-12-02 13:24:14 UTC  CROP  P02 P02_c01.jpg scan_box=1224,91,1412,159 size=700x253
2026-12-02 13:24:14 UTC  CROP  P03 P03_c01.jpg scan_box=891,163,1174,230 size=700x166
2026-12-02 13:24:14 UTC  CROP  P07 P07_c01.jpg scan_box=790,368,907,442 size=700x443
2026-12-02 13:24:14 UTC  CROP  P07 P07_c02.jpg scan_box=986,379,1067,451 size=700x622
2026-12-02 13:24:14 UTC  CROP  P13 P13_c01.jpg scan_box=1217,659,1353,718 size=700x304
2026-12-02 13:24:14 UTC  CROP  P14 P14_c01.jpg scan_box=454,708,594,788 size=700x400
2026-12-02 13:24:15 UTC  CROP  P16 P16_c01.jpg scan_box=245,788,651,868 size=700x138 on=page.jpg
2026-12-02 13:24:15 UTC  CROP  P16 P16_c02.jpg scan_box=621,788,1139,868 size=700x108 on=page.jpg
2026-12-02 13:25:46 UTC  CROP  X01 X01_c01.jpg scan_box=793,665,942,721 size=700x263 on=G02
2026-12-02 13:25:46 UTC  CROP  P10 P10_c01.jpg scan_box=1413,507,1623,583 size=700x253
2026-12-02 13:26:30 UTC  READINGS  places=7 letters=12 seen_sha256=c93ca610d8c30305d8098917e75e77507f466925a0569424887399056c37e0eb
2026-12-02 13:27:54 UTC  CROP  X02 X02_c01.jpg scan_box=1166,165,1372,232 size=700x228 on=G01
2026-12-02 13:29:25 UTC  APPLY  places=7 changed=6 page_sha256=9857e4201d5ee96ab29da3828f4db18f36b7f8330df0ab6d85b5d3957a82669a answers_sha256=a2e30ff84d3deba4fbaf82cdcc8a6e54923d288bdfd3f6b6e363946bbd9533cc unknown_commands=0
2026-12-02 13:29:25 UTC  DONE  all conditions hold
2026-12-02 13:38:41 UTC  APPLY  places=7 changed=6 page_sha256=b80acf327b802271c2ad2dffdd429b8f26711e46a9d6df85be41846c884199b2 answers_sha256=a2e30ff84d3deba4fbaf82cdcc8a6e54923d288bdfd3f6b6e363946bbd9533cc unknown_commands=0
2026-12-02 13:38:41 UTC  DONE  all conditions hold
2026-12-02 14:19:20 UTC  DONE  all conditions hold
```
