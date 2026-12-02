# How the run worked: Q14_03_14_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_03_14_058

Page: cote 14, scan 58. Written by tools/done.py from out/progress.log, 2026-12-02 13:39:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:11:40 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=16
2026-12-02 13:13:00 UTC  CROP  P02 P02_c01.jpg scan_box=1416,164,1672,260 size=700x262
2026-12-02 13:13:00 UTC  CROP  P05 P05_c01.jpg scan_box=230,446,478,587 size=700x398
2026-12-02 13:13:00 UTC  CROP  P06 P06_c01.jpg scan_box=399,458,671,597 size=700x358
2026-12-02 13:13:00 UTC  CROP  P07 P07_c01.jpg scan_box=702,582,800,664 size=700x586
2026-12-02 13:13:00 UTC  CROP  P08 P08_c01.jpg scan_box=656,775,726,843 size=700x680
2026-12-02 13:13:01 UTC  CROP  P08 P08_c02.jpg scan_box=1044,866,1495,960 size=700x146
2026-12-02 13:13:01 UTC  CROP  P10 P10_c01.jpg scan_box=163,1344,341,1440 size=700x378
2026-12-02 13:13:01 UTC  CROP  P13 P13_c01.jpg scan_box=588,1778,752,1898 size=700x512
2026-12-02 13:13:01 UTC  CROP  P14 P14_c01.jpg scan_box=367,2019,598,2103 size=700x255
2026-12-02 13:13:01 UTC  CROP  P14 P14_c02.jpg scan_box=642,2001,1126,2106 size=700x152
2026-12-02 13:13:02 UTC  CROP  P15 P15_c01.jpg scan_box=233,2103,326,2149 size=700x346
2026-12-02 13:13:02 UTC  CROP  P16 P16_c01.jpg scan_box=423,2091,656,2150 size=700x177
2026-12-02 13:13:02 UTC  CROP  P16 P16_c02.jpg scan_box=661,2091,959,2150 size=700x139
2026-12-02 13:13:02 UTC  CROP  P17 P17_c01.jpg scan_box=24,1542,192,1743 size=585x700 on=G04
2026-12-02 13:15:08 UTC  READINGS  places=11 letters=21 seen_sha256=d77dd5ce8b1025b01021ae350af14837c5ac4db44f077a1b11b0db6c710b8e17
2026-12-02 13:16:36 UTC  CROP  P08 P08_c03.jpg scan_box=699,981,939,1065 size=700x245
2026-12-02 13:19:07 UTC  APPLY  places=11 changed=8 page_sha256=9865d784850db09f42c4d5d7b8e63252949f249b534863d92a0b743cd5082a66 answers_sha256=86260573ac5e3bc209dc6a335fa5842243d4f964d01d17d343515c237ad78196 unknown_commands=0
2026-12-02 13:19:07 UTC  DONE  all conditions hold
2026-12-02 13:37:40 UTC  DONE  all conditions hold
2026-12-02 13:39:16 UTC  DONE  all conditions hold
```
