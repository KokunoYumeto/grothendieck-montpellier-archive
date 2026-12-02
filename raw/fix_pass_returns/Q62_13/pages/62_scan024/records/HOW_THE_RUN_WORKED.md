# How the run worked: Q62_13_62_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_13_62_024

Page: cote 62, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:26:33 UTC  PLACES  places=4 pictures=5 his=0 placed_by_map=14
2026-12-02 12:27:33 UTC  CROP  P02 P02_c01.jpg scan_box=337,1018,509,1086 size=700x277
2026-12-02 12:27:34 UTC  CROP  P03 P03_c01.jpg scan_box=747,1101,916,1165 size=700x265
2026-12-02 12:27:34 UTC  CROP  P14 P14_c01.jpg scan_box=500,1963,637,2064 size=700x516
2026-12-02 12:27:34 UTC  CROP  P15 P15_c01.jpg scan_box=41,880,393,1376 size=497x700 on=page.jpg
2026-12-02 12:27:34 UTC  CROP  P15 P15_c02.jpg scan_box=1472,228,1636,293 size=700x277 on=page.jpg
2026-12-02 12:27:35 UTC  CROP  P01 P01_c01.jpg scan_box=1166,639,1353,698 size=700x221
2026-12-02 12:28:21 UTC  READINGS  places=4 letters=5 seen_sha256=ceab4b66d09ef26524e7e356ff5a35487ee25161433cdadd815cc12415f440b2
2026-12-02 12:29:16 UTC  CROP  P13 P13_c01.jpg scan_box=1152,1768,1590,1829 size=700x97
2026-12-02 12:30:40 UTC  APPLY  places=4 changed=4 page_sha256=aafc91ba816649c520da533e6f368a5b38f25f9eb4aab0375589012001fafec0 answers_sha256=501aba26a36d26e06e6d11f1bc43e79cbfaca93ee2d4e795344271a05328c8e9 unknown_commands=0
2026-12-02 12:30:40 UTC  DONE  all conditions hold
2026-12-02 13:07:40 UTC  DONE  all conditions hold
2026-12-02 13:11:24 UTC  DONE  all conditions hold
```
