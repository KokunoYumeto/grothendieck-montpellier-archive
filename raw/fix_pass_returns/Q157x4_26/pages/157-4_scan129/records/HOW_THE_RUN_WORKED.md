# How the run worked: Q157x4_26_157-4_129

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_26_157-4_129

Page: cote 157-4, scan 129. Written by tools/done.py from out/progress.log, 2026-12-03 15:52:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:47:23 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=18
2026-12-03 15:48:32 UTC  CROP  P01 P01_c01.jpg scan_box=323,72,575,170 size=700x272
2026-12-03 15:48:32 UTC  CROP  P02 P02_c01.jpg scan_box=600,81,849,173 size=700x259
2026-12-03 15:48:32 UTC  CROP  P04 P04_c01.jpg scan_box=427,170,534,238 size=700x445
2026-12-03 15:48:32 UTC  CROP  P05 P05_c01.jpg scan_box=922,163,1064,224 size=700x301
2026-12-03 15:48:33 UTC  CROP  P06 P06_c01.jpg scan_box=780,223,1060,293 size=700x175
2026-12-03 15:48:33 UTC  CROP  P13 P13_c01.jpg scan_box=515,2011,632,2068 size=700x341
2026-12-03 15:48:33 UTC  CROP  P14 P14_c01.jpg scan_box=378,2056,648,2167 size=700x288
2026-12-03 15:48:33 UTC  CROP  P09 P09_c01.jpg scan_box=863,1103,1016,1162 size=700x270
2026-12-03 15:48:34 UTC  CROP  P11 P11_c01.jpg scan_box=800,1351,962,1420 size=700x298
2026-12-03 15:48:34 UTC  CROP  X01 X01_c01.jpg scan_box=921,424,1040,497 size=700x429 on=G01
2026-12-03 15:49:24 UTC  READINGS  places=7 letters=7 seen_sha256=bf608afc32c3d270519274865679243caaa7727adfc4a96d58415096dcb1c66f
2026-12-03 15:52:05 UTC  APPLY  places=7 changed=7 page_sha256=b607865ac73856880862377621ba35cef2d7ac0521d978ae8ef1a4aea27a4cbe answers_sha256=5d6fe2a753e1f0e33883b86fa168c6e87e5643ed21c44ba77805393050d85189 unknown_commands=0
2026-12-03 15:52:05 UTC  DONE  all conditions hold
```
