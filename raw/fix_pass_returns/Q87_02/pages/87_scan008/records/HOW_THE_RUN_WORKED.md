# How the run worked: Q87_02_87_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_02_87_008

Page: cote 87, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 13:30:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:16:54 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=17
2026-12-02 12:18:28 UTC  CROP  P01 P01_c01.jpg scan_box=295,50,476,144 size=700x364
2026-12-02 12:18:28 UTC  CROP  P02 P02_c01.jpg scan_box=658,53,842,147 size=700x358
2026-12-02 12:18:28 UTC  CROP  P03 P03_c01.jpg scan_box=905,65,1127,159 size=700x296
2026-12-02 12:18:28 UTC  CROP  P05 P05_c01.jpg scan_box=761,155,838,260 size=513x700
2026-12-02 12:18:29 UTC  CROP  P09 P09_c01.jpg scan_box=1588,497,1667,570 size=700x647
2026-12-02 12:18:29 UTC  CROP  P10 P10_c01.jpg scan_box=281,575,492,668 size=700x309
2026-12-02 12:18:29 UTC  CROP  P11 P11_c01.jpg scan_box=1556,596,1658,681 size=700x583
2026-12-02 12:18:29 UTC  CROP  P11 P11_c02.jpg scan_box=277,703,525,780 size=700x217
2026-12-02 12:18:29 UTC  CROP  P15 P15_c01.jpg scan_box=1511,1960,1610,2037 size=700x544
2026-12-02 12:18:29 UTC  CROP  P16 P16_c01.jpg scan_box=900,2133,1140,2234 size=700x295
2026-12-02 12:18:30 UTC  CROP  P17 P17_c01.jpg scan_box=477,2282,589,2344 size=700x388
2026-12-02 12:21:39 UTC  READINGS  places=10 letters=19 seen_sha256=2b6e20b40ab1732d68f037bf5b0788db3bc780d265f84677b995932bc1a1d884
2026-12-02 12:25:43 UTC  APPLY  places=10 changed=3 page_sha256=7bdb48fe81d8c5bd7da17da3f4b60a17147bdbf63b900e7614a9f93d9b829d6b answers_sha256=50e3bf9345cd181fbb149cf3a792f2b53e9e55352852c018a2a7640ced60c8f0 unknown_commands=0
2026-12-02 12:25:43 UTC  DONE  all conditions hold
2026-12-02 13:30:28 UTC  DONE  all conditions hold
```
