# How the run worked: Q93_36_93_235

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_36_93_235

Page: cote 93, scan 235. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:18:40 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=17
2026-12-02 13:19:49 UTC  CROP  P01 P01_c01.jpg scan_box=1141,44,1387,202 size=700x450
2026-12-02 13:19:49 UTC  CROP  P03 P03_c01.jpg scan_box=384,558,759,660 size=700x190
2026-12-02 13:19:50 UTC  CROP  P03 P03_c02.jpg scan_box=426,677,776,757 size=700x160
2026-12-02 13:19:50 UTC  CROP  P03 P03_c03.jpg scan_box=427,764,815,844 size=700x144
2026-12-02 13:19:51 UTC  CROP  P04 P04_c01.jpg scan_box=258,849,650,918 size=700x123
2026-12-02 13:19:51 UTC  CROP  P04 P04_c02.jpg scan_box=256,916,773,991 size=700x102
2026-12-02 13:19:52 UTC  CROP  P04 P04_c03.jpg scan_box=255,990,722,1056 size=700x99
2026-12-02 13:19:52 UTC  CROP  P05 P05_c01.jpg scan_box=522,1038,873,1106 size=700x136
2026-12-02 13:19:53 UTC  CROP  P06 P06_c01.jpg scan_box=1019,1018,1190,1086 size=700x278
2026-12-02 13:19:53 UTC  CROP  P07 P07_c01.jpg scan_box=656,1069,909,1147 size=700x216
2026-12-02 13:19:54 UTC  CROP  P09 P09_c01.jpg scan_box=1125,1193,1428,1286 size=700x215
2026-12-02 13:19:54 UTC  CROP  P11 P11_c01.jpg scan_box=1230,1363,1464,1450 size=700x260
2026-12-02 13:19:54 UTC  CROP  P13 P13_c01.jpg scan_box=543,1555,829,1712 size=700x384
2026-12-02 13:19:55 UTC  CROP  P13 P13_c02.jpg scan_box=818,1554,1165,1667 size=700x228
2026-12-02 13:19:55 UTC  CROP  P14 P14_c01.jpg scan_box=484,1679,800,1775 size=700x213
2026-12-02 13:19:56 UTC  CROP  P15 P15_c01.jpg scan_box=640,1744,964,1855 size=700x240
2026-12-02 13:19:56 UTC  CROP  P15 P15_c02.jpg scan_box=1317,1734,1573,1829 size=700x260
2026-12-02 13:19:57 UTC  CROP  P17 P17_c01.jpg scan_box=590,1981,654,2053 size=622x700
2026-12-02 13:19:57 UTC  CROP  P18 P18_c01.jpg scan_box=764,2020,920,2132 size=700x503
2026-12-02 13:19:58 UTC  CROP  P18 P18_c02.jpg scan_box=955,1996,1141,2130 size=700x504
2026-12-02 13:21:57 UTC  READINGS  places=13 letters=26 seen_sha256=c9230921d667348521fe0c1597d4038a23a9769d9540f18909502c26ec705701
2026-12-02 13:26:07 UTC  APPLY  places=13 changed=9 page_sha256=e5b7ae87214dfd46cba50da8a38499924a4a103e182900f9af97c85b0887128e answers_sha256=631683d6baff6f63c7ad118626b4ca8c9d0a6ecf67041bc1756b18ee8b66b0a1 unknown_commands=0
2026-12-02 13:26:07 UTC  DONE  all conditions hold
2026-12-02 13:27:37 UTC  APPLY  places=13 changed=9 page_sha256=e5b7ae87214dfd46cba50da8a38499924a4a103e182900f9af97c85b0887128e answers_sha256=a67c7e215ba41b095bece11b2a7ad6989e8037dfd04df8b16983a7dc7d0df0b0 unknown_commands=0
2026-12-02 13:27:38 UTC  DONE  all conditions hold
2026-12-02 13:28:27 UTC  APPLY  places=13 changed=9 page_sha256=e5b7ae87214dfd46cba50da8a38499924a4a103e182900f9af97c85b0887128e answers_sha256=d97df3a164dc6952600c14e6be019ce06c79924520d235a1b1f25556bf741c72 unknown_commands=0
2026-12-02 13:28:28 UTC  DONE  all conditions hold
2026-12-02 13:29:03 UTC  DONE  all conditions hold
```
