# How the run worked: Q119_03_119_255

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_03_119_255

Page: cote 119, scan 255. Written by tools/done.py from out/progress.log, 2026-12-02 19:45:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:31:00 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=4
2026-12-02 19:31:59 UTC  CROP  P05 P05_c01.jpg scan_box=1424,19,1622,114 size=700x336
2026-12-02 19:32:00 UTC  CROP  P05 P05_c02.jpg scan_box=30,2025,163,2125 size=700x526
2026-12-02 19:32:01 UTC  CROP  P07 P07_c01.jpg scan_box=26,630,91,764 size=340x700
2026-12-02 19:32:01 UTC  CROP  P08 P08_c01.jpg scan_box=22,1528,99,1661 size=405x700
2026-12-02 19:32:41 UTC  READINGS  places=4 letters=7 seen_sha256=b5e2688d4f7f1bff710d037264ad56b504c1a431036d288d0bd51dd5fe5ad0d8
2026-12-02 19:34:19 UTC  APPLY  places=4 changed=3 page_sha256=08f0826d77ec494e23cb6aab2732b5c9476a1e938be222424027d8a9d6b8f354 answers_sha256=418f87d16b3c3024ee3796edf0d3ed229ddefa33a789b707cdad1edd33393494 unknown_commands=0
2026-12-02 19:34:19 UTC  DONE  all conditions hold
2026-12-02 19:45:16 UTC  DONE  all conditions hold
```
