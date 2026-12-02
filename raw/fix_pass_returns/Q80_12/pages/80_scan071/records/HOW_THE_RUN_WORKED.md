# How the run worked: Q80_12_80_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_12_80_071

Page: cote 80, scan 71. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:08:53 UTC  PLACES  places=5 pictures=2 his=0 placed_by_map=7
2026-12-02 13:09:55 UTC  CROP  P03 P03_c01.jpg scan_box=1108,290,1349,389 size=700x288
2026-12-02 13:09:55 UTC  CROP  P06 P06_c01.jpg scan_box=260,612,802,754 size=700x183
2026-12-02 13:09:55 UTC  CROP  P07 P07_c01.jpg scan_box=255,765,601,883 size=700x239
2026-12-02 13:09:55 UTC  CROP  P08 P08_c01.jpg scan_box=24,108,332,389 size=700x639
2026-12-02 13:09:56 UTC  CROP  P09 P09_c01.jpg scan_box=16,277,457,658 size=700x605
2026-12-02 13:09:56 UTC  CROP  P09 P09_c02.jpg scan_box=16,562,473,895 size=700x510
2026-12-02 13:09:56 UTC  CROP  P09 P09_c03.jpg scan_box=16,777,430,1058 size=700x475
2026-12-02 13:12:30 UTC  READINGS  places=5 letters=10 seen_sha256=28ecad9a11fca79d5dbb38f86f4f1c6607e3b952e7b873405e6192880cb4a6f0
2026-12-02 13:15:10 UTC  APPLY  places=5 changed=4 page_sha256=61ae4a23292113865dfe746c0405ed87a98239de92ef992903dfd30752ace1d6 answers_sha256=0b5985b1e1252e3451e4ddc9a7c15a342c13333229de5d0b0e4ee1526f4a5048 unknown_commands=0
2026-12-02 13:15:10 UTC  DONE  all conditions hold
2026-12-02 13:29:29 UTC  DONE  all conditions hold
```
