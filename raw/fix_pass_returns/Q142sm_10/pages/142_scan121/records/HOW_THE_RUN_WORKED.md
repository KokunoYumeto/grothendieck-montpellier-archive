# How the run worked: Q142sm_10_142_121

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142sm_10_142_121

Page: cote 142, scan 121. Written by tools/done.py from out/progress.log, 2026-12-02 15:49:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:42:42 UTC  PLACES  places=4 pictures=6 his=0 placed_by_map=8
2026-12-02 15:44:08 UTC  CROP  P05 P05_c01.jpg scan_box=1359,138,1463,208 size=700x471
2026-12-02 15:44:08 UTC  CROP  P07 P07_c01.jpg scan_box=1064,188,1441,260 size=700x134
2026-12-02 15:44:09 UTC  CROP  P17 P17_c01.jpg scan_box=585,1099,882,1199 size=700x236
2026-12-02 15:44:09 UTC  CROP  P17 P17_c02.jpg scan_box=600,1198,884,1288 size=700x222
2026-12-02 15:44:10 UTC  CROP  P24 P24_c01.jpg scan_box=1029,1941,1179,2050 size=700x509
2026-12-02 15:44:10 UTC  CROP  X01 X01_c01.jpg scan_box=681,753,898,881 size=700x413 on=G03
2026-12-02 15:45:34 UTC  READINGS  places=4 letters=4 seen_sha256=1be1b824d14db5a4e7d4f1b4d2f5a86ecd0347e538d2302aa6ffbaa44ffe20a9
2026-12-02 15:47:05 UTC  CROP  X01 X01_c02.jpg scan_box=1119,744,1254,849 size=700x544 on=G03
2026-12-02 15:49:44 UTC  APPLY  places=4 changed=3 page_sha256=7fc4458f1e3c1fd2342072c4c243e6c23cdfb7fc7c64b98780fc19d30ab7bc6c answers_sha256=c07c9c6e7049bba4ca54d8b78d774d14e578e7a68d957e21045580222c02800d unknown_commands=0
2026-12-02 15:49:45 UTC  DONE  all conditions hold
```
