# How the run worked: Q142s_11_142_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_11_142_079

Page: cote 142, scan 79. Written by tools/done.py from out/progress.log, 2026-12-02 15:58:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:53:04 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=17
2026-12-02 15:54:03 UTC  CROP  P03 P03_c01.jpg scan_box=992,853,1093,918 size=700x450
2026-12-02 15:54:04 UTC  CROP  P05 P05_c01.jpg scan_box=688,1092,1106,1257 size=700x276
2026-12-02 15:54:04 UTC  CROP  P05 P05_c02.jpg scan_box=706,1222,1096,1397 size=700x314
2026-12-02 15:54:04 UTC  CROP  P07 P07_c01.jpg scan_box=284,1501,468,1643 size=700x540
2026-12-02 15:54:04 UTC  CROP  P15 P15_c01.jpg scan_box=620,1865,1214,2095 size=700x271
2026-12-02 15:54:04 UTC  CROP  P16 P16_c01.jpg scan_box=307,2140,441,2196 size=700x293
2026-12-02 15:54:04 UTC  CROP  P19 P19_c01.jpg scan_box=0,1383,615,1830 size=700x509 on=page.jpg
2026-12-02 15:54:04 UTC  CROP  P19 P19_c02.jpg scan_box=0,1762,471,2288 size=627x700 on=page.jpg
2026-12-02 15:54:05 UTC  CROP  X01 X01_c01.jpg scan_box=971,2204,1221,2314 size=700x308 on=G03
2026-12-02 15:55:14 UTC  READINGS  places=7 letters=8 seen_sha256=4eb19cc9b590fb45c9e8f6705bfae6a96dd97b3a1e9ccfe81f9da2bbc4930966
2026-12-02 15:56:17 UTC  CROP  P19 P19_c03.jpg scan_box=63,1586,639,2240 size=617x700 on=page.jpg
2026-12-02 15:58:31 UTC  APPLY  places=7 changed=3 page_sha256=9ec30cf0579d6b55f73f7dbd23824f415e7290b3f540868c95edbb6e2be83f2d answers_sha256=c395a7c4c1bb9a1d0a3570dee104bbc0c67a6e8603277ab091dbc8f10b04542a unknown_commands=0
2026-12-02 15:58:31 UTC  DONE  all conditions hold
```
