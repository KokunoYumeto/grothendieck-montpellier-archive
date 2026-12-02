# How the run worked: Q148s_01_148_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_01_148_003

Page: cote 148, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 15:49:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:45:56 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=23
2026-12-02 15:46:48 UTC  CROP  P02 P02_c01.jpg scan_box=1299,256,1449,345 size=700x415
2026-12-02 15:46:48 UTC  CROP  P04 P04_c01.jpg scan_box=234,500,379,582 size=700x396
2026-12-02 15:46:49 UTC  CROP  P06 P06_c01.jpg scan_box=962,681,1499,764 size=700x108
2026-12-02 15:46:49 UTC  CROP  P12 P12_c01.jpg scan_box=816,1432,928,1537 size=700x656
2026-12-02 15:46:49 UTC  CROP  P17 P17_c01.jpg scan_box=677,1899,811,1985 size=700x449
2026-12-02 15:46:49 UTC  CROP  P19 P19_c01.jpg scan_box=1331,1910,1636,1978 size=700x156
2026-12-02 15:46:49 UTC  CROP  P21 P21_c01.jpg scan_box=1077,2057,1172,2132 size=700x553
2026-12-02 15:46:49 UTC  CROP  P22 P22_c01.jpg scan_box=405,2160,608,2264 size=700x359
2026-12-02 15:46:50 UTC  CROP  P26 P26_c01.jpg scan_box=58,2258,116,2337 size=514x700 on=G04
2026-12-02 15:47:29 UTC  READINGS  places=9 letters=10 seen_sha256=ace4b610af23b5d6be7d22e6f9cbf25f209c619ec9b94ff87a347c586dae029a
2026-12-02 15:48:21 UTC  CROP  X01 X01_c01.jpg scan_box=530,1558,814,1653 size=700x234 on=G03
2026-12-02 15:48:21 UTC  CROP  P22 P22_c02.jpg scan_box=297,2056,406,2187 size=582x700 on=G04
2026-12-02 15:48:21 UTC  CROP  X02 X02_c01.jpg scan_box=379,2057,595,2161 size=700x337 on=G04
2026-12-02 15:49:38 UTC  APPLY  places=9 changed=9 page_sha256=c6399916bcd49a19e549ae9d837bfd3d6f8949ee890fa9b3ef93b4b9625839f9 answers_sha256=20788017b81a7b616100dfc2025366e363992217d64a4b9c40e357ab7f2d13e0 unknown_commands=0
2026-12-02 15:49:38 UTC  DONE  all conditions hold
```
