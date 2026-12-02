# How the run worked: Q10s_03_10_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_03_10_048

Page: cote 10, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:57:40 UTC  PLACES  places=10 pictures=8 his=0 placed_by_map=31
2026-12-02 15:59:32 UTC  CROP  P05 P05_c01.jpg scan_box=1226,212,1661,347 size=700x217
2026-12-02 15:59:32 UTC  CROP  P05 P05_c02.jpg scan_box=496,174,668,233 size=700x240
2026-12-02 15:59:32 UTC  CROP  P08 P08_c01.jpg scan_box=467,528,581,588 size=700x368
2026-12-02 15:59:33 UTC  CROP  P10 P10_c01.jpg scan_box=791,447,1295,621 size=700x242 on=page.jpg
2026-12-02 15:59:33 UTC  CROP  P12 P12_c01.jpg scan_box=608,614,707,659 size=700x318
2026-12-02 15:59:33 UTC  CROP  P15 P15_c01.jpg scan_box=183,753,325,827 size=700x365
2026-12-02 15:59:33 UTC  CROP  P16 P16_c01.jpg scan_box=785,718,1023,810 size=700x271
2026-12-02 15:59:33 UTC  CROP  P19 P19_c01.jpg scan_box=281,1154,502,1213 size=700x187
2026-12-02 15:59:34 UTC  CROP  P20 P20_c01.jpg scan_box=1375,1304,1535,1364 size=700x262
2026-12-02 15:59:34 UTC  CROP  P28 P28_c01.jpg scan_box=934,1704,1240,1775 size=700x162
2026-12-02 15:59:34 UTC  CROP  P28 P28_c02.jpg scan_box=1034,1776,1202,1853 size=700x321
2026-12-02 15:59:34 UTC  CROP  P31 P31_c01.jpg scan_box=156,2620,782,2772 size=700x170 on=page.jpg
2026-12-02 16:00:53 UTC  READINGS  places=10 letters=11 seen_sha256=9e76b555fa2aafccd03e2a573e120a20b366a9110f73778797e164db88640a7d
2026-12-02 16:03:30 UTC  APPLY  places=10 changed=4 page_sha256=20bea2d0fe26d6b9109ccb8d7d856e75403bdb6a544357d2fea36ba0ebcb530c answers_sha256=2fb8e88fccd372220fc96511214b877dbe611d237f68667281ee3348518277ec unknown_commands=0
2026-12-02 16:03:30 UTC  DONE  all conditions hold
```
