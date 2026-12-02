# How the run worked: Q156x5s_05_156-5_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_05_156-5_041

Page: cote 156-5, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 16:28:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| changed, without a close-up | 2 |
| kept, on a close-up | 5 |

Changed without a close-up: P13 (none (G03 x0.82)), P16 (none (G04 x1.00)).

## The log

```
2026-12-02 16:01:32 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=19
2026-12-02 16:03:09 UTC  CROP  P02 P02_c01.jpg scan_box=502,69,817,178 size=700x242
2026-12-02 16:03:09 UTC  CROP  P02 P02_c02.jpg scan_box=863,61,1380,290 size=700x310
2026-12-02 16:03:09 UTC  CROP  P04 P04_c01.jpg scan_box=662,655,876,748 size=700x304
2026-12-02 16:03:09 UTC  CROP  P05 P05_c01.jpg scan_box=900,649,1139,750 size=700x296
2026-12-02 16:03:09 UTC  CROP  P06 P06_c01.jpg scan_box=320,785,554,879 size=700x281
2026-12-02 16:03:10 UTC  CROP  P08 P08_c01.jpg scan_box=878,895,1052,1005 size=700x443
2026-12-02 16:03:10 UTC  CROP  P11 P11_c01.jpg scan_box=318,1221,956,1326 size=700x115
2026-12-02 16:03:10 UTC  CROP  P17 P17_c01.jpg scan_box=1394,1603,1552,1700 size=700x430
2026-12-02 16:03:10 UTC  CROP  P18 P18_c01.jpg scan_box=629,1927,947,2036 size=700x240
2026-12-02 16:03:10 UTC  CROP  P18 P18_c02.jpg scan_box=618,2020,953,2101 size=700x169
2026-12-02 16:03:10 UTC  CROP  P18 P18_c03.jpg scan_box=658,2088,1283,2182 size=700x105
2026-12-02 16:03:10 UTC  CROP  P19 P19_c01.jpg scan_box=353,2180,855,2313 size=700x185
2026-12-02 16:03:11 UTC  CROP  X01 X01_c01.jpg scan_box=743,1789,899,1875 size=700x386 on=G05
2026-12-02 16:05:22 UTC  READINGS  places=11 letters=11 seen_sha256=67fdd0c355c7bf643269b60e8e99b2fc0b90f50963faaeeca040a281cdb2e245
2026-12-02 16:25:41 UTC  APPLY  places=11 changed=6 page_sha256=5e590e0bc53d6eb62ff25becbf4f148068f0afdff37bc0b1acbe9c9f44f63493 answers_sha256=fe42d15e19fdf3db0ac95a94dfa629e11c50c84d5ae64f9c6b9c2d24c39f3395 unknown_commands=0
2026-12-02 16:25:42 UTC  DONE  all conditions hold
2026-12-02 16:28:29 UTC  DONE  all conditions hold
```
