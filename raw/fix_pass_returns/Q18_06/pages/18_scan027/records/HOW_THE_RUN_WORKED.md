# How the run worked: Q18_06_18_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_06_18_027

Page: cote 18, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:42:08 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=20
2026-12-02 11:43:34 UTC  CROP  P01 P01_c01.jpg scan_box=831,247,996,306 size=700x250
2026-12-02 11:43:34 UTC  CROP  P03 P03_c01.jpg scan_box=1167,391,1277,463 size=700x458
2026-12-02 11:43:35 UTC  CROP  P04 P04_c01.jpg scan_box=836,501,950,563 size=700x381
2026-12-02 11:43:35 UTC  CROP  P05 P05_c01.jpg scan_box=748,562,1015,684 size=700x320
2026-12-02 11:43:35 UTC  CROP  P06 P06_c01.jpg scan_box=826,673,1028,819 size=700x506
2026-12-02 11:43:35 UTC  CROP  P07 P07_c01.jpg scan_box=705,864,979,957 size=700x238
2026-12-02 11:43:35 UTC  CROP  P08 P08_c01.jpg scan_box=1158,1040,1566,1173 size=700x228
2026-12-02 11:43:36 UTC  CROP  P10 P10_c01.jpg scan_box=306,1384,464,1489 size=700x465 on=G04
2026-12-02 11:43:36 UTC  CROP  P12 P12_c01.jpg scan_box=624,1488,1067,1585 size=700x153
2026-12-02 11:43:36 UTC  CROP  P14 P14_c01.jpg scan_box=819,1612,916,1675 size=700x455
2026-12-02 11:43:36 UTC  CROP  P15 P15_c01.jpg scan_box=485,1707,984,1788 size=700x114
2026-12-02 11:43:36 UTC  CROP  P17 P17_c01.jpg scan_box=641,1773,971,1893 size=700x255
2026-12-02 11:43:37 UTC  CROP  P19 P19_c01.jpg scan_box=842,1929,1185,2006 size=700x157
2026-12-02 11:43:37 UTC  CROP  P20 P20_c01.jpg scan_box=539,2008,862,2088 size=700x173
2026-12-02 11:45:18 UTC  READINGS  places=14 letters=27 seen_sha256=dd46e8095527cebe6b742a1d09b99267aa5d2237f3c410bdeefeef7f5f864d4a
2026-12-02 11:48:09 UTC  APPLY  places=14 changed=5 page_sha256=7759efc162281fd7b455f22f843eea5b273fcf8c46d339c291c3a83f1345eb9b answers_sha256=ddcd51c298eb96716f00fb517725b7f88f242271eb84ed6a6576e4116a683745 unknown_commands=0
2026-12-02 11:48:09 UTC  DONE  all conditions hold
2026-12-02 12:04:51 UTC  DONE  all conditions hold
```
