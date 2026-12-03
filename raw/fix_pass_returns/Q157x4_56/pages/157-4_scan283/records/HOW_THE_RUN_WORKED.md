# How the run worked: Q157x4_56_157-4_283

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_56_157-4_283

Page: cote 157-4, scan 283. Written by tools/done.py from out/progress.log, 2026-12-03 16:43:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 6 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:25:07 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=33
2026-12-03 16:27:02 UTC  CROP  P02 P02_c01.jpg scan_box=1171,96,1260,167 size=700x558
2026-12-03 16:27:02 UTC  CROP  P04 P04_c01.jpg scan_box=372,314,975,448 size=700x156
2026-12-03 16:27:02 UTC  CROP  P05 P05_c01.jpg scan_box=485,440,650,559 size=700x505
2026-12-03 16:27:03 UTC  CROP  P06 P06_c01.jpg scan_box=833,413,957,525 size=700x632
2026-12-03 16:27:03 UTC  CROP  P08 P08_c01.jpg scan_box=1174,482,1341,591 size=700x457
2026-12-03 16:27:03 UTC  CROP  P14 P14_c01.jpg scan_box=985,722,1474,870 size=700x212
2026-12-03 16:27:03 UTC  CROP  P18 P18_c01.jpg scan_box=10,348,184,678 size=369x700 on=G02
2026-12-03 16:27:03 UTC  CROP  P18 P18_c02.jpg scan_box=26,808,236,1236 size=343x700 on=G02
2026-12-03 16:27:04 UTC  CROP  P18 P18_c03.jpg scan_box=119,361,239,885 size=160x700 on=G02
2026-12-03 16:27:04 UTC  CROP  P20 P20_c01.jpg scan_box=973,947,1658,1100 size=700x156
2026-12-03 16:27:04 UTC  CROP  P23 P23_c01.jpg scan_box=543,1471,937,1613 size=700x252
2026-12-03 16:27:04 UTC  CROP  P26 P26_c01.jpg scan_box=465,1582,616,1678 size=700x445
2026-12-03 16:27:04 UTC  CROP  P28 P28_c01.jpg scan_box=248,1692,564,1808 size=700x257
2026-12-03 16:27:04 UTC  CROP  P29 P29_c01.jpg scan_box=543,1742,1133,1890 size=700x176
2026-12-03 16:27:05 UTC  CROP  P29 P29_c02.jpg scan_box=1215,1727,1670,1846 size=700x183
2026-12-03 16:27:05 UTC  CROP  P33 P33_c01.jpg scan_box=1362,2098,1666,2209 size=700x256
2026-12-03 16:29:29 UTC  READINGS  places=13 letters=13 seen_sha256=90c6a692138b0d4841574821d24020f89ebcd3ace6018a5d69e3398c4cc382f7
2026-12-03 16:31:54 UTC  CROP  X01 X01_c01.jpg scan_box=1119,1536,1331,1618 size=700x271 on=G04
2026-12-03 16:31:54 UTC  CROP  X02 X02_c01.jpg scan_box=591,781,983,894 size=700x202 on=G03
2026-12-03 16:35:56 UTC  APPLY  places=13 changed=11 page_sha256=b229aec8e5541cee52a38bff10ff0cdd75f7125ef0f5d9d213b1ec32faadb2ec answers_sha256=4e855f3e7d6b4264336385491a38e1327d4af06f752943533eaaa6beb4ecc89e unknown_commands=0
2026-12-03 16:35:57 UTC  DONE  all conditions hold
2026-12-03 16:43:51 UTC  DONE  all conditions hold
```
