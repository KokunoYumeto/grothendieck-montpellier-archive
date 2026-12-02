# How the run worked: Q91_09_91_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_09_91_065

Page: cote 91, scan 65. Written by tools/done.py from out/progress.log, 2026-12-02 13:12:55 UTC.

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
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:49:29 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=18
2026-12-02 12:51:14 UTC  CROP  P02 P02_c01.jpg scan_box=660,588,1044,672 size=700x153 on=page.jpg
2026-12-02 12:51:15 UTC  CROP  P07 P07_c01.jpg scan_box=790,1143,978,1225 size=700x305
2026-12-02 12:51:15 UTC  CROP  P11 P11_c01.jpg scan_box=1425,1665,1520,1710 size=700x332
2026-12-02 12:51:15 UTC  CROP  P12 P12_c01.jpg scan_box=1215,1757,1339,1815 size=700x327
2026-12-02 12:51:15 UTC  CROP  P18 P18_c01.jpg scan_box=1131,2141,1235,2220 size=700x532
2026-12-02 12:51:16 UTC  CROP  P18 P18_c02.jpg scan_box=1260,2148,1542,2218 size=700x174
2026-12-02 12:52:28 UTC  READINGS  places=5 letters=9 seen_sha256=c438100fcac1c9b499ce353dfe93c63097fe179cf49ce2c92a2cf8f3a33f3ddc
2026-12-02 12:54:55 UTC  APPLY  places=5 changed=2 page_sha256=ea303b93105215de5e0307cbecb4056766e7018340985a87e2017c81a7094a2d answers_sha256=bcf2c967455b38734bc251f86a73a88f5e65fa6a98bf963d32c0f1a88d58167b unknown_commands=0
2026-12-02 12:54:55 UTC  DONE  all conditions hold
2026-12-02 12:57:46 UTC  APPLY  places=5 changed=2 page_sha256=ea303b93105215de5e0307cbecb4056766e7018340985a87e2017c81a7094a2d answers_sha256=57ab12df8218f49dd3ac0c2518a2a206d45338f0722a709e8185ac81b9bcb2ee unknown_commands=0
2026-12-02 12:57:46 UTC  DONE  all conditions hold
2026-12-02 13:01:46 UTC  DONE  all conditions hold
2026-12-02 13:12:55 UTC  DONE  all conditions hold
```
