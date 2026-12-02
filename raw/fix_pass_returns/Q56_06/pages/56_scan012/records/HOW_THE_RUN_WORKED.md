# How the run worked: Q56_06_56_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_06_56_012

Page: cote 56, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:28:04 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=11
2026-12-02 12:29:09 UTC  CROP  P01 P01_c01.jpg scan_box=215,159,417,213 size=700x187
2026-12-02 12:29:09 UTC  CROP  P02 P02_c01.jpg scan_box=796,142,890,211 size=700x514
2026-12-02 12:29:09 UTC  CROP  P03 P03_c01.jpg scan_box=707,497,812,566 size=700x460
2026-12-02 12:29:09 UTC  CROP  P05 P05_c01.jpg scan_box=315,832,892,892 size=700x73
2026-12-02 12:29:10 UTC  CROP  P05 P05_c02.jpg scan_box=918,830,1206,876 size=700x112
2026-12-02 12:29:10 UTC  CROP  P06 P06_c01.jpg scan_box=696,870,789,938 size=700x512
2026-12-02 12:29:10 UTC  CROP  P08 P08_c01.jpg scan_box=1481,935,1556,993 size=700x541
2026-12-02 12:29:10 UTC  CROP  P09 P09_c01.jpg scan_box=853,1004,938,1064 size=700x494
2026-12-02 12:29:10 UTC  CROP  P11 P11_c01.jpg scan_box=207,1208,847,1403 size=700x213
2026-12-02 12:29:11 UTC  CROP  P11 P11_c02.jpg scan_box=1096,1072,1652,1351 size=700x351
2026-12-02 12:30:00 UTC  CROP  P11 P11_c03.jpg scan_box=350,1345,961,1428 size=700x95
2026-12-02 12:30:35 UTC  READINGS  places=9 letters=18 seen_sha256=e82eee967abea605c5e59ab0f84d6cca2232f02d5e618889eb551792e8fc9419
2026-12-02 12:33:17 UTC  APPLY  places=9 changed=7 page_sha256=fbcb149b6508020709b82d9e8ce0add2659bea9c0a5efdfaa3d4ae9724320a3c answers_sha256=7451642f1eded6494c0febe5a3e447f30e33fefc9bd7aa2ad76e535cc11d4c5b unknown_commands=0
2026-12-02 12:33:17 UTC  DONE  all conditions hold
2026-12-02 12:52:04 UTC  APPLY  places=9 changed=7 page_sha256=fbcb149b6508020709b82d9e8ce0add2659bea9c0a5efdfaa3d4ae9724320a3c answers_sha256=22eef34781807b31e1062e8fb695a2ad20952b08a369ce2f7a36105ce4e92084 unknown_commands=0
2026-12-02 12:52:04 UTC  DONE  all conditions hold
2026-12-02 12:59:21 UTC  DONE  all conditions hold
```
