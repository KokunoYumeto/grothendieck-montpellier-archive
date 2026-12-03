# How the run worked: Q157x4_19_157-4_092

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_19_157-4_092

Page: cote 157-4, scan 92. Written by tools/done.py from out/progress.log, 2026-12-03 20:17:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:08:40 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=22
2026-12-03 20:08:59 UTC  CROP  P01 P01_c01.jpg scan_box=723,112,1112,241 size=700x232
2026-12-03 20:09:00 UTC  CROP  P01 P01_c02.jpg scan_box=1407,90,1661,197 size=700x295
2026-12-03 20:09:00 UTC  CROP  P04 P04_c01.jpg scan_box=467,586,1085,709 size=700x139
2026-12-03 20:09:00 UTC  CROP  P04 P04_c02.jpg scan_box=1134,495,1642,648 size=700x211
2026-12-03 20:09:00 UTC  CROP  P08 P08_c01.jpg scan_box=1300,713,1567,826 size=700x296
2026-12-03 20:09:00 UTC  CROP  P10 P10_c01.jpg scan_box=598,872,1092,1090 size=700x309
2026-12-03 20:09:00 UTC  CROP  P10 P10_c02.jpg scan_box=1077,837,1598,1051 size=700x288
2026-12-03 20:09:00 UTC  CROP  P11 P11_c01.jpg scan_box=1363,1190,1636,1317 size=700x326
2026-12-03 20:09:00 UTC  CROP  P14 P14_c01.jpg scan_box=293,1840,496,1961 size=700x417
2026-12-03 20:09:00 UTC  CROP  P22 P22_c01.jpg scan_box=426,2292,1045,2351 size=700x67
2026-12-03 20:09:17 UTC  READINGS  places=7 letters=7 seen_sha256=11990bf8331ffb80e4c541ca55871da132ec800452775d0b1cc2de389480d128
2026-12-03 20:09:35 UTC  CROP  P12 P12_c01.jpg scan_box=727,1458,1009,1599 size=700x350 on=G03
2026-12-03 20:10:10 UTC  APPLY  places=7 changed=4 page_sha256=63f0676e9b5fd94608808c3a00814980bdf8a96b1a73a2e81e1c5a5176a49db7 answers_sha256=be43c787d9945c6a21f2e48a7fb23f0128f2bbfc66f735c4ab700fa842983291 unknown_commands=0
2026-12-03 20:10:10 UTC  DONE  all conditions hold
2026-12-03 20:16:50 UTC  DONE  all conditions hold
2026-12-03 20:17:52 UTC  DONE  all conditions hold
```
