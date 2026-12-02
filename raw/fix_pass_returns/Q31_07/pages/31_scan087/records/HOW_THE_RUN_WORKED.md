# How the run worked: Q31_07_31_087

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_07_31_087

Page: cote 31, scan 87. Written by tools/done.py from out/progress.log, 2026-12-02 13:40:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:45:52 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=2
2026-12-02 12:46:50 UTC  CROP  P01 P01_c01.jpg scan_box=645,147,788,224 size=700x377
2026-12-02 12:46:53 UTC  CROP  P02 P02_c01.jpg scan_box=224,241,547,332 size=700x197
2026-12-02 12:47:49 UTC  READINGS  places=2 letters=4 seen_sha256=18d3d67f9e346dd2546c1e59c96119b9a503027f3e658f9e3a2b829036008f6e
2026-12-02 12:49:03 UTC  APPLY  places=2 changed=0 page_sha256=4c03eb6804dac1326a97a2a802ff8d29d16c9bee3a319a3273beba999ded868a answers_sha256=86d242b62fec2b4c8cfe71fbdac56a64f1894ff2c879ef577fc4872c488c96b7 unknown_commands=0
2026-12-02 12:49:04 UTC  DONE  all conditions hold
2026-12-02 13:40:54 UTC  DONE  all conditions hold
```
