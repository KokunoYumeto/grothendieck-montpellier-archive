# How the run worked: Q134x2_19_134-2_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_19_134-2_028

Page: cote 134-2, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 13:24:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 1 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: P31 (none (G05 x0.95)).

## The log

```
2026-12-02 13:08:46 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=40
2026-12-02 13:11:12 UTC  CROP  P02 P02_c01.jpg scan_box=686,50,1107,145 size=700x158
2026-12-02 13:11:13 UTC  CROP  P23 P23_c01.jpg scan_box=1499,761,1627,843 size=700x448
2026-12-02 13:11:13 UTC  CROP  P41 P41_c01.jpg scan_box=25,428,180,512 size=700x379 on=G03
2026-12-02 13:11:13 UTC  CROP  P42 P42_c01.jpg scan_box=12,506,196,786 size=460x700 on=page.jpg
2026-12-02 13:11:13 UTC  CROP  P43 P43_c01.jpg scan_box=19,669,227,797 size=700x431 on=G03
2026-12-02 13:11:14 UTC  CROP  X01 X01_c01.jpg scan_box=38,799,205,899 size=700x419 on=G03
2026-12-02 13:11:14 UTC  CROP  P30 P30_c01.jpg scan_box=215,993,339,1066 size=700x412 on=G05
2026-12-02 13:11:14 UTC  CROP  P01 P01_c01.jpg scan_box=788,16,921,63 size=700x247
2026-12-02 13:11:14 UTC  CROP  P03 P03_c01.jpg scan_box=1300,154,1372,211 size=700x554
2026-12-02 13:11:14 UTC  CROP  P10 P10_c01.jpg scan_box=396,429,509,479 size=700x310
2026-12-02 13:11:14 UTC  CROP  P11 P11_c01.jpg scan_box=1506,411,1688,487 size=700x292
2026-12-02 13:11:15 UTC  CROP  P13 P13_c01.jpg scan_box=317,554,891,605 size=700x62
2026-12-02 13:11:15 UTC  CROP  P14 P14_c01.jpg scan_box=1015,493,1482,582 size=700x133
2026-12-02 13:11:15 UTC  CROP  P16 P16_c01.jpg scan_box=440,683,583,740 size=700x279
2026-12-02 13:11:15 UTC  CROP  P18 P18_c01.jpg scan_box=1273,685,1358,739 size=700x445
2026-12-02 13:11:16 UTC  CROP  P34 P34_c01.jpg scan_box=952,1217,1141,1273 size=700x207
2026-12-02 13:14:09 UTC  READINGS  places=14 letters=14 seen_sha256=d828f58fa2ac7f80b083559d7a807c3016c277cacf2beb945b366f1222c59290
2026-12-02 13:18:20 UTC  CROP  P06 P06_c01.jpg scan_box=218,316,1109,369 size=700x42 on=G02
2026-12-02 13:18:20 UTC  CROP  P20 P20_c01.jpg scan_box=510,751,648,809 size=700x294 on=G04
2026-12-02 13:18:20 UTC  CROP  P25 P25_c01.jpg scan_box=435,800,530,873 size=700x538 on=G04
2026-12-02 13:18:20 UTC  CROP  X03 X03_c01.jpg scan_box=419,1284,611,1339 size=700x201 on=G06
2026-12-02 13:20:33 UTC  CROP-REFUSED  P41 used=20 cap=16
2026-12-02 13:22:45 UTC  APPLY  places=14 changed=11 page_sha256=cff6e236fb59c3752c9151169f5179f59a95cd27a658625d6efd8e47a41befa8 answers_sha256=d36e713209d197a6adbd50b7b9b0803f3885828f9b4bffcfaff4717dea37a3c2 unknown_commands=0
2026-12-02 13:22:45 UTC  DONE  all conditions hold
2026-12-02 13:24:50 UTC  DONE  all conditions hold
```
