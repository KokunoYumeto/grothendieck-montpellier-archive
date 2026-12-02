# How the run worked: P79_26_79_252

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_26_79_252

Page: cote 79, scan 252. Written by tools/done.py from out/progress.log, 2026-12-02 08:53:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:34:41 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=17
2026-12-02 08:36:21 UTC  CROP  P01 P01_c01.jpg scan_box=970,133,1068,214 size=700x579
2026-12-02 08:36:21 UTC  CROP  P02 P02_c01.jpg scan_box=551,240,1036,342 size=700x147
2026-12-02 08:36:21 UTC  CROP  P02 P02_c02.jpg scan_box=551,332,1132,429 size=700x117
2026-12-02 08:36:21 UTC  CROP  P05 P05_c01.jpg scan_box=293,582,554,657 size=700x201
2026-12-02 08:36:22 UTC  CROP  P07 P07_c01.jpg scan_box=500,766,704,907 size=700x484
2026-12-02 08:36:22 UTC  CROP  P08 P08_c01.jpg scan_box=534,916,904,1005 size=700x168
2026-12-02 08:36:22 UTC  CROP  P08 P08_c02.jpg scan_box=545,1002,1212,1094 size=700x97
2026-12-02 08:36:22 UTC  CROP  P10 P10_c01.jpg scan_box=282,1238,373,1304 size=700x508
2026-12-02 08:36:23 UTC  CROP  P11 P11_c01.jpg scan_box=454,1217,639,1281 size=700x242
2026-12-02 08:36:23 UTC  CROP  P13 P13_c01.jpg scan_box=759,1427,1007,1512 size=700x240
2026-12-02 08:36:23 UTC  CROP  P15 P15_c01.jpg scan_box=1044,1606,1247,1685 size=700x272
2026-12-02 08:36:23 UTC  CROP  P16 P16_c01.jpg scan_box=507,1738,838,1866 size=700x271
2026-12-02 08:36:23 UTC  CROP  P16 P16_c02.jpg scan_box=887,1720,1083,1839 size=700x425
2026-12-02 08:36:23 UTC  CROP  P16 P16_c03.jpg scan_box=1352,1696,1648,1932 size=700x558
2026-12-02 08:36:23 UTC  CROP  P17 P17_c01.jpg scan_box=545,2055,921,2169 size=700x212
2026-12-02 08:36:24 UTC  CROP  P17 P17_c02.jpg scan_box=550,2158,927,2255 size=700x180
2026-12-02 08:37:56 UTC  CROP  X01 X01_c01.jpg scan_box=1027,1081,1137,1172 size=700x579 on=G03
2026-12-02 08:37:56 UTC  CROP  P16 P16_c04.jpg scan_box=514,1845,844,1952 size=700x227
2026-12-02 08:39:21 UTC  READINGS  places=11 letters=22 seen_sha256=89ec4c1f244cfc4b58cc22d2d260c21beca3ab773ddd21e06882b67433bf087d
2026-12-02 08:43:54 UTC  APPLY  places=11 changed=5 page_sha256=3e3a38db20423c04ce2c5cfcf423b6b7387aca66a590ac71382cd804c65fc92f answers_sha256=9f4fb1799e5fee33e07751aaa3a2e74a5ee9dc9ba027714311a9e05b413156df unknown_commands=0
2026-12-02 08:43:54 UTC  DONE  all conditions hold
2026-12-02 08:50:06 UTC  APPLY  places=11 changed=5 page_sha256=3e3a38db20423c04ce2c5cfcf423b6b7387aca66a590ac71382cd804c65fc92f answers_sha256=79709cfcdb82b4abc9355a5670df8ac628df63f7c2c4364dac1af7d0f6392ec1 unknown_commands=0
2026-12-02 08:50:06 UTC  DONE  all conditions hold
2026-12-02 08:53:59 UTC  DONE  all conditions hold
```
