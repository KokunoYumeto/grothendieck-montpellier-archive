# How the run worked: Q12s_04_12_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_04_12_064

Page: cote 12, scan 64. Written by tools/done.py from out/progress.log, 2026-12-02 15:50:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:44:39 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=6
2026-12-02 15:45:32 UTC  CROP  P01 P01_c01.jpg scan_box=944,215,1138,298 size=700x299
2026-12-02 15:45:33 UTC  CROP  P03 P03_c01.jpg scan_box=1372,970,1460,1077 size=576x700
2026-12-02 15:45:33 UTC  CROP  P05 P05_c01.jpg scan_box=1100,1378,1555,1458 size=700x123
2026-12-02 15:45:34 UTC  CROP  P06 P06_c01.jpg scan_box=553,2021,836,2114 size=700x230
2026-12-02 15:45:34 UTC  CROP  P06 P06_c02.jpg scan_box=855,1973,1193,2079 size=700x220
2026-12-02 15:45:35 UTC  CROP  P06 P06_c03.jpg scan_box=1202,1998,1630,2111 size=700x185
2026-12-02 15:47:20 UTC  READINGS  places=4 letters=5 seen_sha256=182fd809bd3556eec8912832f828048d0121311316ac6ef8c73d09d71ecf2b06
2026-12-02 15:50:46 UTC  APPLY  places=4 changed=3 page_sha256=9a5b9c05669220480058149d19351861e64fd31bfc8d03d2d2d3add700bacd04 answers_sha256=1e178fe60466360c19ade3ab55e55f02d4bf9803ac0039a3278c8edb6fcfb22e unknown_commands=0
2026-12-02 15:50:47 UTC  DONE  all conditions hold
```
