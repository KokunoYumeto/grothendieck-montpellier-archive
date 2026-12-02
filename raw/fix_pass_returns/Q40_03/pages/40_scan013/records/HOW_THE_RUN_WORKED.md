# How the run worked: Q40_03_40_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_03_40_013

Page: cote 40, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 19:04:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 18:49:26 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=14
2026-12-02 18:49:51 UTC  CROP  P01 P01_c01.jpg scan_box=916,122,1084,208 size=700x358
2026-12-02 18:49:52 UTC  CROP  P02 P02_c01.jpg scan_box=368,220,462,275 size=700x410
2026-12-02 18:49:52 UTC  CROP  P03 P03_c01.jpg scan_box=938,273,1118,340 size=700x261
2026-12-02 18:49:52 UTC  CROP  P04 P04_c01.jpg scan_box=1042,527,1125,594 size=700x565
2026-12-02 18:49:53 UTC  CROP  P07 P07_c01.jpg scan_box=924,890,1007,960 size=700x590
2026-12-02 18:49:53 UTC  CROP  P11 P11_c01.jpg scan_box=445,1588,515,1657 size=700x690
2026-12-02 18:49:54 UTC  CROP  P12 P12_c01.jpg scan_box=848,1756,1158,1839 size=700x187
2026-12-02 18:49:54 UTC  CROP  P14 P14_c01.jpg scan_box=316,1915,767,2035 size=700x186
2026-12-02 18:50:33 UTC  READINGS  places=8 letters=16 seen_sha256=64e8d5db41759ac9771e6eb38aa37c664ada830fd46227ce4c90648219071210
2026-12-02 18:51:15 UTC  CROP  P12 P12_c02.jpg scan_box=962,1767,1051,1823 size=700x440
2026-12-02 18:52:15 UTC  APPLY  places=8 changed=2 page_sha256=f3f1dc343fb266e00348bce6f4595e21b2b35e4c6dce57a504b883d121a1aef2 answers_sha256=4f5f4d8ff51fa029f787998066e1a26853c7b59309c588a4a92067d2b61fc939 unknown_commands=0
2026-12-02 18:52:15 UTC  DONE  all conditions hold
2026-12-02 19:04:22 UTC  DONE  all conditions hold
```
