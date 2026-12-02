# How the run worked: Q147sm_11_147_137

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q147sm_11_147_137

Page: cote 147, scan 137. Written by tools/done.py from out/progress.log, 2026-12-02 15:46:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:39:42 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=20
2026-12-02 15:40:25 UTC  CROP  P01 P01_c01.jpg scan_box=584,34,725,175 size=700x700
2026-12-02 15:40:25 UTC  CROP  P01 P01_c02.jpg scan_box=834,29,1149,189 size=700x356
2026-12-02 15:40:25 UTC  CROP  P02 P02_c01.jpg scan_box=1430,69,1650,190 size=700x385
2026-12-02 15:40:25 UTC  CROP  P05 P05_c01.jpg scan_box=1449,356,1651,434 size=700x270
2026-12-02 15:40:25 UTC  CROP  P07 P07_c01.jpg scan_box=534,579,671,679 size=700x511
2026-12-02 15:40:26 UTC  CROP  P08 P08_c01.jpg scan_box=892,556,1043,661 size=700x487
2026-12-02 15:40:26 UTC  CROP  P09 P09_c01.jpg scan_box=1086,547,1234,670 size=700x582
2026-12-02 15:40:26 UTC  CROP  P10 P10_c01.jpg scan_box=312,840,970,956 size=700x123
2026-12-02 15:40:26 UTC  CROP  P11 P11_c01.jpg scan_box=661,967,1108,1092 size=700x196
2026-12-02 15:40:27 UTC  CROP  P12 P12_c01.jpg scan_box=1351,948,1449,1042 size=700x671
2026-12-02 15:40:27 UTC  CROP  P16 P16_c01.jpg scan_box=638,1776,954,2105 size=672x700
2026-12-02 15:40:27 UTC  CROP  P17 P17_c01.jpg scan_box=446,2168,667,2258 size=700x285
2026-12-02 15:40:27 UTC  CROP  X01 X01_c01.jpg scan_box=954,1546,1341,1654 size=700x195 on=G03
2026-12-02 15:42:52 UTC  READINGS  places=12 letters=16 seen_sha256=7c796867daf6e960fd0a126219365f7faed9e7d5c7100a5cfa57daa6a94d1777
2026-12-02 15:44:34 UTC  CROP  P11 P11_c02.jpg scan_box=301,981,447,1101 size=700x575
2026-12-02 15:46:20 UTC  APPLY  places=12 changed=6 page_sha256=227d475a3ac8a4afbbcb732a36ad3b26af3dbde17c92539695870b28e7022428 answers_sha256=17e128fe4233cae28f933b3376f9e54372c356148f87d994a4da621e5f02c805 unknown_commands=0
2026-12-02 15:46:20 UTC  DONE  all conditions hold
```
