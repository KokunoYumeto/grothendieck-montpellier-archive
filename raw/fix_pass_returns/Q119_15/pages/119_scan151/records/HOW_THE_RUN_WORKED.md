# How the run worked: Q119_15_119_151

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_15_119_151

Page: cote 119, scan 151. Written by tools/done.py from out/progress.log, 2026-12-02 19:36:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:31:38 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=14
2026-12-02 19:32:39 UTC  CROP  P03 P03_c01.jpg scan_box=315,459,593,546 size=700x219
2026-12-02 19:32:40 UTC  CROP  P04 P04_c01.jpg scan_box=785,460,1012,531 size=700x219
2026-12-02 19:32:41 UTC  CROP  P05 P05_c01.jpg scan_box=1266,521,1555,612 size=700x220
2026-12-02 19:32:43 UTC  CROP  P09 P09_c01.jpg scan_box=297,1278,462,1338 size=700x255
2026-12-02 19:32:44 UTC  CROP  P11 P11_c01.jpg scan_box=1288,1303,1658,1433 size=700x246
2026-12-02 19:32:45 UTC  CROP  P12 P12_c01.jpg scan_box=468,1417,986,1515 size=700x132
2026-12-02 19:32:46 UTC  CROP  P12 P12_c02.jpg scan_box=404,1535,980,1659 size=700x151
2026-12-02 19:32:47 UTC  CROP  P12 P12_c03.jpg scan_box=960,1524,1328,1712 size=700x358
2026-12-02 19:32:48 UTC  CROP  P15 P15_c01.jpg scan_box=27,2226,171,2350 size=700x603
2026-12-02 19:32:50 UTC  CROP  P16 P16_c01.jpg scan_box=15,382,538,984 size=608x700 on=page.jpg
2026-12-02 19:32:51 UTC  CROP  P16 P16_c02.jpg scan_box=11,701,454,1271 size=544x700 on=page.jpg
2026-12-02 19:32:52 UTC  CROP  P16 P16_c03.jpg scan_box=7,1047,367,1466 size=601x700 on=page.jpg
2026-12-02 19:34:10 UTC  READINGS  places=11 letters=22 seen_sha256=2db3abdcd63c40b250e6f17ff1cebf3109c75df3c2d126b9b399c42957d3e9fa
2026-12-02 19:35:07 UTC  CROP  P12 P12_c04.jpg scan_box=470,1549,596,1636 size=700x483
2026-12-02 19:36:28 UTC  APPLY  places=11 changed=6 page_sha256=54f684594711128ab1008bdf39b72493f727d419507565a0ce7b7b9d36cd721c answers_sha256=94d80c10ea31edc888c716a57faee8e7c4e4cbee56e2b2dc8ec2739a1017e680 unknown_commands=0
2026-12-02 19:36:29 UTC  DONE  all conditions hold
```
