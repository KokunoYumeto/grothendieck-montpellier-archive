# How the run worked: Q19_09_19_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_09_19_051

Page: cote 19, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:56:46 UTC  PLACES  places=8 pictures=2 his=0 placed_by_map=15
2026-12-02 11:57:38 UTC  CROP  P04 P04_c01.jpg scan_box=1452,186,1570,251 size=700x386
2026-12-02 11:57:38 UTC  CROP  P06 P06_c01.jpg scan_box=869,268,1011,372 size=700x513
2026-12-02 11:57:38 UTC  CROP  P07 P07_c01.jpg scan_box=922,228,1567,372 size=700x156
2026-12-02 11:57:39 UTC  CROP  P10 P10_c01.jpg scan_box=1050,597,1210,671 size=700x324
2026-12-02 11:57:39 UTC  CROP  P11 P11_c01.jpg scan_box=268,716,462,799 size=700x299 on=G02
2026-12-02 11:57:39 UTC  CROP  P12 P12_c01.jpg scan_box=604,703,688,769 size=700x550
2026-12-02 11:57:39 UTC  CROP  P13 P13_c01.jpg scan_box=1222,676,1328,744 size=700x449
2026-12-02 11:57:39 UTC  CROP  P15 P15_c01.jpg scan_box=851,734,1191,853 size=700x245
2026-12-02 11:58:58 UTC  CROP  P11 P11_c02.jpg scan_box=610,514,944,594 size=700x168 on=G02
2026-12-02 11:58:59 UTC  CROP  P13 P13_c02.jpg scan_box=1229,669,1663,744 size=700x121
2026-12-02 11:59:41 UTC  READINGS  places=8 letters=15 seen_sha256=75af7998c849c85fcda0f6125fa556e0e96dee0c2bfb4aa933dd8e48b93e31af
2026-12-02 12:00:57 UTC  CROP  X01 X01_c01.jpg scan_box=1347,666,1665,742 size=700x167 on=G02
2026-12-02 12:01:42 UTC  APPLY  places=8 changed=6 page_sha256=218b5dbe1ef6b4fdcf42e27934894dd11afda92e8da4c4362300265b98d1a99c answers_sha256=045b91af23833cec296edaa1622aac4190d9b82286b55523a747eb21f20db0b7 unknown_commands=0
2026-12-02 12:01:43 UTC  DONE  all conditions hold
2026-12-02 12:10:27 UTC  DONE  all conditions hold
```
