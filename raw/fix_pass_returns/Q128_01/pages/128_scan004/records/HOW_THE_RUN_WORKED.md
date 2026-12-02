# How the run worked: Q128_01_128_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_01_128_004

Page: cote 128, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:58:56 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=10
2026-12-02 12:59:56 UTC  CROP  P01 P01_c01.jpg scan_box=235,62,549,175 size=700x252
2026-12-02 12:59:56 UTC  CROP  P05 P05_c01.jpg scan_box=173,642,481,789 size=700x334
2026-12-02 12:59:56 UTC  CROP  P05 P05_c02.jpg scan_box=645,654,1009,779 size=700x240
2026-12-02 12:59:57 UTC  CROP  P05 P05_c03.jpg scan_box=1011,650,1269,725 size=700x203
2026-12-02 12:59:57 UTC  CROP  P06 P06_c01.jpg scan_box=504,1057,659,1148 size=700x411
2026-12-02 12:59:57 UTC  CROP  P07 P07_c01.jpg scan_box=1147,1106,1452,1203 size=700x223
2026-12-02 12:59:57 UTC  CROP  P08 P08_c01.jpg scan_box=561,1296,755,1413 size=700x422
2026-12-02 12:59:58 UTC  CROP  P10 P10_c01.jpg scan_box=610,1784,813,1887 size=700x355
2026-12-02 12:59:58 UTC  CROP  P10 P10_c02.jpg scan_box=904,1776,1182,1870 size=700x237
2026-12-02 13:00:57 UTC  READINGS  places=6 letters=11 seen_sha256=32360e6c98551b56d7c79c91d25e83092f3aa92357e655bad784b52da42d4a76
2026-12-02 13:01:39 UTC  CROP  P05 P05_c04.jpg scan_box=343,712,529,791 size=700x297
2026-12-02 13:02:36 UTC  APPLY  places=6 changed=3 page_sha256=6d398c0d953fde7f125527afab57f8005359e6aca04230db79206ac8e0670fac answers_sha256=8970d1ace4402fb979053f5aa40261f439e848368628333d8f324b57062797fe unknown_commands=0
2026-12-02 13:02:36 UTC  DONE  all conditions hold
2026-12-02 13:28:26 UTC  DONE  all conditions hold
```
