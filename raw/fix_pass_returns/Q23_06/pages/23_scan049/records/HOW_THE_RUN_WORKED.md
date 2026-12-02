# How the run worked: Q23_06_23_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_06_23_049

Page: cote 23, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 19:42:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:25:50 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=25
2026-12-02 19:26:37 UTC  CROP  P02 P02_c01.jpg scan_box=123,220,239,381 size=504x700
2026-12-02 19:26:38 UTC  CROP  P03 P03_c01.jpg scan_box=361,373,488,435 size=700x342
2026-12-02 19:26:38 UTC  CROP  P07 P07_c01.jpg scan_box=500,528,654,580 size=700x236
2026-12-02 19:26:38 UTC  CROP  P14 P14_c01.jpg scan_box=732,832,857,912 size=700x448
2026-12-02 19:26:39 UTC  CROP  P15 P15_c01.jpg scan_box=908,827,1017,914 size=700x559
2026-12-02 19:26:39 UTC  CROP  P18 P18_c01.jpg scan_box=468,1163,733,1253 size=700x238
2026-12-02 19:26:40 UTC  CROP  P18 P18_c02.jpg scan_box=174,1215,494,1330 size=700x252
2026-12-02 19:26:40 UTC  CROP  P20 P20_c01.jpg scan_box=595,1341,811,1417 size=700x246
2026-12-02 19:26:40 UTC  CROP  P20 P20_c02.jpg scan_box=795,1326,1051,1410 size=700x230
2026-12-02 19:26:40 UTC  CROP  P24 P24_c01.jpg scan_box=1080,1701,1349,1796 size=700x247
2026-12-02 19:26:41 UTC  CROP  P25 P25_c01.jpg scan_box=1336,1690,1460,1766 size=700x429
2026-12-02 19:27:29 UTC  CROP  P01 P01_c01.jpg scan_box=328,91,418,167 size=700x591
2026-12-02 19:27:30 UTC  CROP  P17 P17_c01.jpg scan_box=719,938,916,989 size=700x181
2026-12-02 19:27:30 UTC  CROP  P21 P21_c01.jpg scan_box=1067,1419,1256,1470 size=700x189
2026-12-02 19:27:31 UTC  CROP  P25 P25_c02.jpg scan_box=76,2131,231,2269 size=700x623 on=page.jpg
2026-12-02 19:27:59 UTC  READINGS  places=12 letters=23 seen_sha256=f6154de23c2cf62101d50d3df115a52b9d470a98293744cd0d79ab212dea00f0
2026-12-02 19:29:51 UTC  APPLY  places=12 changed=3 page_sha256=c41ce13b7a8d01bff65507c0b353c71bfbeb9e9d5606abde5c74112e3aa361fe answers_sha256=b4a0c00be8301179b9e6fdf4490478e0cc137947091954431d5fe121b6ccd40e unknown_commands=0
2026-12-02 19:29:51 UTC  DONE  all conditions hold
2026-12-02 19:42:14 UTC  DONE  all conditions hold
```
