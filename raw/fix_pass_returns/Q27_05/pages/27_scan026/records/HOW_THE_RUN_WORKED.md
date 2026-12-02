# How the run worked: Q27_05_27_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q27_05_27_026

Page: cote 27, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 13:09:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:24:03 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=19
2026-12-02 12:25:35 UTC  CROP  P03 P03_c01.jpg scan_box=481,452,550,538 size=562x700
2026-12-02 12:25:35 UTC  CROP  P04 P04_c01.jpg scan_box=442,797,519,874 size=700x700
2026-12-02 12:25:36 UTC  CROP  P05 P05_c01.jpg scan_box=677,759,860,856 size=700x371
2026-12-02 12:25:36 UTC  CROP  P06 P06_c01.jpg scan_box=792,892,897,971 size=700x527
2026-12-02 12:25:36 UTC  CROP  P07 P07_c01.jpg scan_box=306,988,389,1079 size=638x700
2026-12-02 12:25:36 UTC  CROP  P11 P11_c01.jpg scan_box=1126,1160,1405,1274 size=700x286
2026-12-02 12:25:37 UTC  CROP  P15 P15_c01.jpg scan_box=926,1737,1231,1821 size=700x193
2026-12-02 12:25:37 UTC  CROP  P16 P16_c01.jpg scan_box=669,1848,763,1933 size=700x633
2026-12-02 12:25:37 UTC  CROP  P16 P16_c02.jpg scan_box=474,1964,781,2039 size=700x171
2026-12-02 12:25:37 UTC  CROP  P17 P17_c01.jpg scan_box=193,2033,313,2130 size=700x566
2026-12-02 12:25:38 UTC  CROP  P19 P19_c01.jpg scan_box=376,2081,522,2137 size=700x268
2026-12-02 12:26:48 UTC  CROP  P03 P03_c02.jpg scan_box=272,457,478,527 size=700x238
2026-12-02 12:27:42 UTC  READINGS  places=11 letters=21 seen_sha256=9fd4e75829469ca02935a9a570e332bcc8f27c677b0eeb345a658680738e631d
2026-12-02 12:30:21 UTC  APPLY  places=11 changed=4 page_sha256=3dd68bfcc866f1a9c2bd30cdfbc0116ddd9285a492df8ef480d5bd2e031a68cc answers_sha256=eb24ea15045543aafd9a0357e04d85aa58c187e5acb1629459a4388a47cc8f9e unknown_commands=0
2026-12-02 12:30:21 UTC  DONE  all conditions hold
2026-12-02 13:09:00 UTC  DONE  all conditions hold
```
