# How the run worked: Q90_01_90_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q90_01_90_016

Page: cote 90, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 13:22:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:05:07 UTC  PLACES  places=10 pictures=2 his=0 placed_by_map=14
2026-12-02 13:06:47 UTC  CROP  P01 P01_c01.jpg scan_box=711,78,785,151 size=700x691
2026-12-02 13:06:47 UTC  CROP  P02 P02_c01.jpg scan_box=791,76,1029,154 size=700x229
2026-12-02 13:06:47 UTC  CROP  P04 P04_c01.jpg scan_box=891,157,978,263 size=575x700
2026-12-02 13:06:48 UTC  CROP  P06 P06_c01.jpg scan_box=828,407,947,505 size=700x576
2026-12-02 13:06:48 UTC  CROP  P07 P07_c01.jpg scan_box=292,506,384,590 size=700x639
2026-12-02 13:06:48 UTC  CROP  P08 P08_c01.jpg scan_box=706,512,930,608 size=700x300
2026-12-02 13:06:48 UTC  CROP  P09 P09_c01.jpg scan_box=348,623,466,686 size=700x374
2026-12-02 13:06:49 UTC  CROP  P10 P10_c01.jpg scan_box=874,693,1193,794 size=700x222
2026-12-02 13:06:49 UTC  CROP  P11 P11_c01.jpg scan_box=1394,693,1575,782 size=700x344
2026-12-02 13:06:49 UTC  CROP  P12 P12_c01.jpg scan_box=1453,778,1549,860 size=700x598
2026-12-02 13:06:50 UTC  CROP  P14 P14_c01.jpg scan_box=1030,881,1322,982 size=700x242
2026-12-02 13:07:29 UTC  READINGS  places=10 letters=20 seen_sha256=990431698fd1fadedf36f1930d0025d27a16a806b4a748a9ab58f4c352c83590
2026-12-02 13:08:08 UTC  CROP  P13 P13_c01.jpg scan_box=446,899,1037,986 size=700x103
2026-12-02 13:09:02 UTC  APPLY  places=10 changed=3 page_sha256=72c511ae863618af022e33efe82b6ffa5c9d55bef212f992846aaddbbfcfa434 answers_sha256=e1feb6fab2ff282db46c0913e28e08e848414d267623bb142c3bf825263e7414 unknown_commands=0
2026-12-02 13:09:02 UTC  DONE  all conditions hold
2026-12-02 13:22:08 UTC  DONE  all conditions hold
```
