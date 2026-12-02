# How the run worked: Q16s_03_16_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q16s_03_16_042

Page: cote 16, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 15:48:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:44:54 UTC  PLACES  places=5 pictures=6 his=0 placed_by_map=16
2026-12-02 15:45:39 UTC  CROP  P05 P05_c01.jpg scan_box=1348,608,1535,675 size=700x251
2026-12-02 15:45:39 UTC  CROP  P06 P06_c01.jpg scan_box=1152,677,1351,741 size=700x225
2026-12-02 15:45:39 UTC  CROP  P08 P08_c01.jpg scan_box=759,747,1106,828 size=700x163
2026-12-02 15:45:39 UTC  CROP  P11 P11_c01.jpg scan_box=564,972,1248,1099 size=700x130
2026-12-02 15:45:40 UTC  CROP  P15 P15_c01.jpg scan_box=734,1669,953,1733 size=700x205
2026-12-02 15:45:40 UTC  CROP  P16 P16_c01.jpg scan_box=929,1647,1540,1777 size=700x149
2026-12-02 15:45:40 UTC  CROP  P01 P01_c01.jpg scan_box=523,259,878,341 size=700x162
2026-12-02 15:46:33 UTC  READINGS  places=5 letters=5 seen_sha256=bf132237489926998c9ca36905a97d6a042b2fc974f63d57bd7e9218bdaf40c1
2026-12-02 15:46:56 UTC  CROP  X01 X01_c01.jpg scan_box=1222,254,1397,342 size=700x352 on=G01
2026-12-02 15:46:56 UTC  CROP  X02 X02_c01.jpg scan_box=1431,614,1522,661 size=700x362 on=G02
2026-12-02 15:47:57 UTC  APPLY  places=5 changed=5 page_sha256=d5359f8e7f1fd0a57c868795be2316c55c085afe4ceeb975c6544bf097391355 answers_sha256=d2c322926f25c6afec967071940c213028ccd5d4376010aa867abc3c45c69a2b unknown_commands=1
2026-12-02 15:47:58 UTC  DONE  all conditions hold
2026-12-02 15:48:22 UTC  APPLY  places=5 changed=5 page_sha256=b34a2cb438d4662f6d6466f5f9c526d2dfc4b985d063d194600a184fe57e198e answers_sha256=d2c322926f25c6afec967071940c213028ccd5d4376010aa867abc3c45c69a2b unknown_commands=0
2026-12-02 15:48:22 UTC  DONE  all conditions hold
```
