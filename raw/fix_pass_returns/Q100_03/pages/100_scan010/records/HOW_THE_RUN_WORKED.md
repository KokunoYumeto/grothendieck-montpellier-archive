# How the run worked: Q100_03_100_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_03_100_010

Page: cote 100, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 13:16:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:45:38 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=18
2026-12-02 12:46:53 UTC  CROP  P10 P10_c01.jpg scan_box=554,730,1094,825 size=700x123 on=page.jpg
2026-12-02 12:46:53 UTC  CROP  P10 P10_c02.jpg scan_box=1011,734,1102,825 size=700x700 on=page.jpg
2026-12-02 12:46:54 UTC  CROP  P11 P11_c01.jpg scan_box=961,587,1015,651 size=591x700 on=G01
2026-12-02 12:46:54 UTC  CROP  P12 P12_c01.jpg scan_box=1000,520,1055,580 size=642x700 on=G01
2026-12-02 12:46:55 UTC  CROP  P19 P19_c01.jpg scan_box=285,527,588,676 size=700x344 on=G01
2026-12-02 12:46:55 UTC  CROP  P20 P20_c01.jpg scan_box=1310,235,1688,664 size=617x700 on=page.jpg
2026-12-02 12:48:29 UTC  READINGS  places=5 letters=7 seen_sha256=f88edd26d2d04eeb114cc87b2ef09953d32117c666f4787162b60a570ec88689
2026-12-02 12:49:59 UTC  APPLY  places=5 changed=4 page_sha256=f9e3e1102afb019dc2b2c066f6b911a66d6ec3749f82ba474b7131cda72a5056 answers_sha256=3287d93e00656d1d812ef23c592cda5a5e66ce05715d11ebed20166d32117df5 unknown_commands=0
2026-12-02 12:49:59 UTC  DONE  all conditions hold
2026-12-02 13:13:26 UTC  APPLY  places=5 changed=4 page_sha256=f9e3e1102afb019dc2b2c066f6b911a66d6ec3749f82ba474b7131cda72a5056 answers_sha256=3a0196d59f62b6e3940cbd213563b4546f67d180d9b5478a26294ac2435b9059 unknown_commands=0
2026-12-02 13:13:26 UTC  DONE  all conditions hold
2026-12-02 13:16:18 UTC  DONE  all conditions hold
```
