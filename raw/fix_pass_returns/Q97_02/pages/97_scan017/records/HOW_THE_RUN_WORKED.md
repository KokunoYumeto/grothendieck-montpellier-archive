# How the run worked: Q97_02_97_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q97_02_97_017

Page: cote 97, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 19:39:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:34:19 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-02 19:35:40 UTC  CROP  P01 P01_c01.jpg scan_box=542,1566,876,1631 size=700x136
2026-12-02 19:35:40 UTC  CROP  P01 P01_c02.jpg scan_box=715,1627,1094,1675 size=700x89
2026-12-02 19:35:41 UTC  CROP  P01 P01_c03.jpg scan_box=1351,1821,1684,1976 size=700x326
2026-12-02 19:37:11 UTC  READINGS  places=1 letters=2 seen_sha256=1e33480fb71abca994e0c03f4212f19f1b66fa4aa26fcf8191333fe7f0aa1daf
2026-12-02 19:39:25 UTC  APPLY  places=1 changed=1 page_sha256=fa5970062bc1dc2e525b0d6d627a1570113c0ce3a871076ea7c1e38468d9fbe6 answers_sha256=2df544186986aac4e51f0562852823355e4e341859aaa32cab8425f77825d056 unknown_commands=0
2026-12-02 19:39:25 UTC  DONE  all conditions hold
```
