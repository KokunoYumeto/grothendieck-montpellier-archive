# How the run worked: Q119_02_119_252

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_02_119_252

Page: cote 119, scan 252. Written by tools/done.py from out/progress.log, 2026-12-02 19:41:37 UTC.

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
| a letter | 3 |

| decided by | places |
|---|---|
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 1 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:37:54 UTC  PLACES  places=3 pictures=6 his=0 placed_by_map=10
2026-12-02 19:38:15 UTC  CROP  P03 P03_c01.jpg scan_box=1481,852,1627,899 size=700x225
2026-12-02 19:38:16 UTC  CROP  P06 P06_c01.jpg scan_box=768,1197,927,1255 size=700x255
2026-12-02 19:38:17 UTC  CROP  P07 P07_c01.jpg scan_box=984,1298,1143,1356 size=700x255
2026-12-02 19:38:24 UTC  READINGS  places=3 letters=6 seen_sha256=e62dc3b99f77b87cda9c6df388d3c85949512e2039ffefe920b765db4d29d0d2
2026-12-02 19:38:51 UTC  APPLY  places=3 changed=0 page_sha256=7273d295198c867f4a509704116cbf878be2ecefb3b2fa229fc220ba55b9eb73 answers_sha256=8f78dbed3f6c2e9e8034904128ba04643b13c7f7edec735a9f010447ccd54bb7 unknown_commands=0
2026-12-02 19:38:52 UTC  DONE  all conditions hold
2026-12-02 19:41:37 UTC  DONE  all conditions hold
```
