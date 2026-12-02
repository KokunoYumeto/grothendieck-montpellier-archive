# How the run worked: Q86_06_86_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_06_86_031

Page: cote 86, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 12:03:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:43:05 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=17
2026-12-02 11:44:01 UTC  CROP  P02 P02_c01.jpg scan_box=578,53,779,149 size=700x334
2026-12-02 11:44:01 UTC  CROP  P05 P05_c01.jpg scan_box=992,391,1231,494 size=700x302
2026-12-02 11:44:01 UTC  CROP  P07 P07_c01.jpg scan_box=1117,447,1644,535 size=700x117
2026-12-02 11:44:01 UTC  CROP  P08 P08_c01.jpg scan_box=1299,639,1658,735 size=700x187
2026-12-02 11:44:02 UTC  CROP  P09 P09_c01.jpg scan_box=277,750,718,838 size=700x140
2026-12-02 11:44:02 UTC  CROP  P11 P11_c01.jpg scan_box=276,816,896,919 size=700x116
2026-12-02 11:44:02 UTC  CROP  P12 P12_c01.jpg scan_box=589,902,905,1009 size=700x237
2026-12-02 11:44:02 UTC  CROP  P14 P14_c01.jpg scan_box=22,479,228,693 size=674x700 on=G01
2026-12-02 11:44:02 UTC  CROP  P15 P15_c01.jpg scan_box=77,622,200,694 size=700x410 on=G01
2026-12-02 11:44:03 UTC  CROP  P17 P17_c01.jpg scan_box=935,1034,1321,1131 size=700x176
2026-12-02 11:44:03 UTC  CROP  P17 P17_c02.jpg scan_box=935,1108,1345,1190 size=700x140
2026-12-02 11:44:03 UTC  CROP  P17 P17_c03.jpg scan_box=936,1179,1384,1271 size=700x144
2026-12-02 11:44:03 UTC  CROP  P18 P18_c01.jpg scan_box=860,1298,1083,1383 size=700x267
2026-12-02 11:44:03 UTC  CROP  P19 P19_c01.jpg scan_box=497,1430,625,1510 size=700x438
2026-12-02 11:44:04 UTC  CROP  P20 P20_c01.jpg scan_box=289,1536,384,1624 size=700x648
2026-12-02 11:45:14 UTC  CROP  P07 P07_c02.jpg scan_box=1491,491,1564,529 size=700x364
2026-12-02 11:45:14 UTC  CROP  P08 P08_c02.jpg scan_box=1502,636,1577,704 size=700x635
2026-12-02 11:45:41 UTC  READINGS  places=15 letters=29 seen_sha256=081d25c8423ec95904b614a460a4920f4d615d9cade800cc783b420c6794e6c4
2026-12-02 11:46:44 UTC  CROP  P16 P16_c01.jpg scan_box=539,1080,605,1140 size=700x636
2026-12-02 11:47:46 UTC  APPLY  places=15 changed=4 page_sha256=40a80ad7f418f826c5a560911143459908f0eba2d06c9289382d76514b4a4ad2 answers_sha256=0d365aaea2dec88f22aa22332ae9353630529bc3d76b754938206cf206025b78 unknown_commands=0
2026-12-02 11:47:46 UTC  DONE  all conditions hold
2026-12-02 12:03:25 UTC  DONE  all conditions hold
```
