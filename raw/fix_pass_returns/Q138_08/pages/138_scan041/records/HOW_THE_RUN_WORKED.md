# How the run worked: Q138_08_138_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_08_138_041

Page: cote 138, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:44:44 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=15
2026-12-02 12:46:03 UTC  CROP  P02 P02_c01.jpg scan_box=252,140,582,280 size=700x297
2026-12-02 12:46:03 UTC  CROP  P03 P03_c01.jpg scan_box=762,125,907,245 size=700x579
2026-12-02 12:46:03 UTC  CROP  P05 P05_c01.jpg scan_box=285,489,619,631 size=700x298
2026-12-02 12:46:03 UTC  CROP  P05 P05_c02.jpg scan_box=677,493,829,574 size=700x373
2026-12-02 12:46:04 UTC  CROP  P10 P10_c01.jpg scan_box=431,827,907,915 size=700x129 on=G03
2026-12-02 12:46:04 UTC  CROP  P11 P11_c01.jpg scan_box=978,787,1153,905 size=700x472
2026-12-02 12:46:04 UTC  CROP  P11 P11_c02.jpg scan_box=1168,785,1519,898 size=700x225
2026-12-02 12:46:04 UTC  CROP  P12 P12_c01.jpg scan_box=443,900,621,987 size=700x342
2026-12-02 12:46:05 UTC  CROP  P13 P13_c01.jpg scan_box=633,1097,1077,1188 size=700x143
2026-12-02 12:46:05 UTC  CROP  P13 P13_c02.jpg scan_box=1122,1082,1367,1184 size=700x291
2026-12-02 12:46:06 UTC  CROP  P14 P14_c01.jpg scan_box=910,1176,1277,1271 size=700x181
2026-12-02 12:46:06 UTC  CROP  P15 P15_c01.jpg scan_box=905,1294,1264,1406 size=700x218
2026-12-02 12:46:06 UTC  CROP  X01 X01_c01.jpg scan_box=1159,62,1267,133 size=700x460 on=G01
2026-12-02 12:47:24 UTC  CROP  P14 P14_c02.jpg scan_box=632,1237,837,1303 size=700x225
2026-12-02 12:48:20 UTC  READINGS  places=9 letters=16 seen_sha256=97e90d59d427ee0b2901ed667d8ba60a17a07b02d574d1bddf004eebd143ef77
2026-12-02 12:49:56 UTC  CROP  X02 X02_c01.jpg scan_box=635,637,719,682 size=700x375 on=G02
2026-12-02 12:52:21 UTC  APPLY  places=9 changed=10 page_sha256=1cff6e2ffb5d3de2076508514ad969268f5699312fe1afa931daf783234f8fd2 answers_sha256=881f15173c890ff45082edd0d1605e4fc311404a541266567da8c7b536c252fc unknown_commands=0
2026-12-02 12:52:22 UTC  DONE  all conditions hold
2026-12-02 12:53:50 UTC  APPLY  places=9 changed=9 page_sha256=dfd2e15702e55c564ee3e05dba7ac53c35c5170798be729f684e1a279eb5e29a answers_sha256=d3d8623709d1cf368471aebe62cf3d4b08e7123a5d809f856fbac02565281c91 unknown_commands=0
2026-12-02 12:53:51 UTC  DONE  all conditions hold
2026-12-02 13:27:30 UTC  DONE  all conditions hold
```
