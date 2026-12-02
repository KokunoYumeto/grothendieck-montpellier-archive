# How the run worked: Q134x2_07_134-2_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_07_134-2_078

Page: cote 134-2, scan 78. Written by tools/done.py from out/progress.log, 2026-12-02 19:40:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:38:56 UTC  PLACES  places=3 pictures=2 his=0 placed_by_map=6
2026-12-02 19:39:21 UTC  CROP  P01 P01_c01.jpg scan_box=796,104,950,171 size=700x305
2026-12-02 19:39:22 UTC  CROP  P05 P05_c01.jpg scan_box=1086,650,1218,704 size=700x286
2026-12-02 19:39:23 UTC  CROP  P06 P06_c01.jpg scan_box=1171,639,1250,705 size=700x585
2026-12-02 19:40:11 UTC  READINGS  places=3 letters=6 seen_sha256=acb354673eae4ce0093dc3c351f46bf43b82379b6240c0b7a616d662f3194c9f
2026-12-02 19:40:36 UTC  APPLY  places=3 changed=2 page_sha256=4f9bc9323efc87b2f5ac2d92dd53a074c8623f57d2b3307d217c6169c8a62c9d answers_sha256=f91bbba42dbdc7a3935e53d5d48a01273e325f4f1106ffd5a676dac165e9c576 unknown_commands=0
2026-12-02 19:40:37 UTC  DONE  all conditions hold
```
