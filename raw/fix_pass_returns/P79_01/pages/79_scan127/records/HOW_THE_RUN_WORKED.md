# How the run worked: P79_01_79_127

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_01_79_127

Page: cote 79, scan 127. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:20:47 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=15
2026-12-02 08:22:30 UTC  CROP  P01 P01_c01.jpg scan_box=795,62,924,180 size=700x640
2026-12-02 08:22:30 UTC  CROP  P01 P01_c02.jpg scan_box=1303,81,1639,180 size=700x206
2026-12-02 08:22:30 UTC  CROP  P01 P01_c03.jpg scan_box=1246,159,1660,240 size=700x137
2026-12-02 08:22:30 UTC  CROP  P02 P02_c01.jpg scan_box=343,390,671,529 size=700x297 on=M01
2026-12-02 08:22:30 UTC  CROP  P03 P03_c01.jpg scan_box=611,545,1079,658 size=700x169
2026-12-02 08:22:31 UTC  CROP  P03 P03_c02.jpg scan_box=990,767,1303,867 size=700x224
2026-12-02 08:22:31 UTC  CROP  P05 P05_c01.jpg scan_box=673,1115,1201,1225 size=700x146
2026-12-02 08:22:31 UTC  CROP  P10 P10_c01.jpg scan_box=682,1559,1068,1684 size=700x227
2026-12-02 08:22:31 UTC  CROP  P10 P10_c02.jpg scan_box=1062,1554,1365,1672 size=700x273
2026-12-02 08:22:31 UTC  CROP  P12 P12_c01.jpg scan_box=1074,1884,1246,1978 size=700x383
2026-12-02 08:22:31 UTC  CROP  P13 P13_c01.jpg scan_box=266,2082,371,2152 size=700x467
2026-12-02 08:22:32 UTC  CROP  P15 P15_c01.jpg scan_box=616,2188,1258,2324 size=700x148
2026-12-02 08:22:32 UTC  CROP  P16 P16_c01.jpg scan_box=6,329,523,822 size=700x668
2026-12-02 08:22:32 UTC  CROP  P16 P16_c02.jpg scan_box=8,785,304,1063 size=700x657
2026-12-02 08:24:10 UTC  READINGS  places=9 letters=18 seen_sha256=145d97ba055b40f8b26833cf69e31816994e10d5f81298d4a20656e396d30b71
2026-12-02 08:26:19 UTC  APPLY  places=9 changed=4 page_sha256=eca98b0926622ff14953dd7f32f5847379596ed43d3d636e2bc24fe63b352aa8 answers_sha256=66bea29f27f82a060a9084635db44ddcc51c00566cd107ac588ab8c6d11352ae unknown_commands=0
2026-12-02 08:26:19 UTC  DONE  all conditions hold
2026-12-02 08:32:06 UTC  DONE  all conditions hold
```
