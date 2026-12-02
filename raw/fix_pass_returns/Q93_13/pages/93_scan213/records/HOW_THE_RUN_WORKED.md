# How the run worked: Q93_13_93_213

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_13_93_213

Page: cote 93, scan 213. Written by tools/done.py from out/progress.log, 2026-12-02 09:42:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:18:31 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=21
2026-12-02 09:19:37 UTC  CROP  P01 P01_c01.jpg scan_box=394,76,574,159 size=700x323
2026-12-02 09:19:37 UTC  CROP  P02 P02_c01.jpg scan_box=240,265,330,350 size=700x661
2026-12-02 09:19:37 UTC  CROP  P06 P06_c01.jpg scan_box=537,360,788,450 size=700x251
2026-12-02 09:19:37 UTC  CROP  P07 P07_c01.jpg scan_box=624,447,817,564 size=700x424
2026-12-02 09:19:38 UTC  CROP  P07 P07_c02.jpg scan_box=814,443,1084,562 size=700x309
2026-12-02 09:19:38 UTC  CROP  P08 P08_c01.jpg scan_box=462,695,635,782 size=700x352
2026-12-02 09:19:38 UTC  CROP  P08 P08_c02.jpg scan_box=778,652,1041,750 size=700x261
2026-12-02 09:19:38 UTC  CROP  P10 P10_c01.jpg scan_box=534,1042,776,1167 size=700x362
2026-12-02 09:19:38 UTC  CROP  P12 P12_c01.jpg scan_box=1352,1048,1639,1132 size=700x205
2026-12-02 09:19:38 UTC  CROP  P13 P13_c01.jpg scan_box=927,1169,1054,1261 size=700x507
2026-12-02 09:19:39 UTC  CROP  P15 P15_c01.jpg scan_box=310,1400,416,1503 size=700x680
2026-12-02 09:19:39 UTC  CROP  P16 P16_c01.jpg scan_box=1430,1380,1657,1481 size=700x311
2026-12-02 09:19:39 UTC  CROP  P18 P18_c01.jpg scan_box=953,1433,1439,1554 size=700x174
2026-12-02 09:19:39 UTC  CROP  P19 P19_c01.jpg scan_box=519,1583,753,1694 size=700x332
2026-12-02 09:19:39 UTC  CROP  P21 P21_c01.jpg scan_box=813,1788,888,1855 size=700x625
2026-12-02 09:20:38 UTC  READINGS  places=13 letters=24 seen_sha256=06595ae4418fb4ed1ad5da33e3be31dc8e1ecf2317f30bdce0e04c472da4320e
2026-12-02 09:22:01 UTC  CROP  X01 X01_c01.jpg scan_box=479,1716,720,1796 size=700x232 on=G06
2026-12-02 09:22:57 UTC  APPLY  places=13 changed=8 page_sha256=be30c6b2f7fc79a37d3031413edb72d1b31908f8aaf2d172e7b2b679c28cda84 answers_sha256=28f3ec754dd6e6276b329dac8c9caf07b15aa03ff12a9f9066343b86213f4606 unknown_commands=0
2026-12-02 09:22:58 UTC  DONE  all conditions hold
2026-12-02 09:42:02 UTC  DONE  all conditions hold
```
