# How the run worked: Q130_02_130_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_02_130_010

Page: cote 130, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 13:14:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:41:15 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=12
2026-12-02 12:42:17 UTC  CROP  P01 P01_c01.jpg scan_box=554,56,977,159 size=700x170
2026-12-02 12:42:17 UTC  CROP  P01 P01_c02.jpg scan_box=1236,61,1475,163 size=700x299
2026-12-02 12:42:18 UTC  CROP  P05 P05_c01.jpg scan_box=386,607,643,688 size=700x221
2026-12-02 12:42:18 UTC  CROP  P06 P06_c01.jpg scan_box=262,683,490,770 size=700x267
2026-12-02 12:42:18 UTC  CROP  P06 P06_c02.jpg scan_box=572,676,665,829 size=425x700
2026-12-02 12:42:18 UTC  CROP  P06 P06_c03.jpg scan_box=197,770,493,1005 size=700x556
2026-12-02 12:42:18 UTC  CROP  P07 P07_c01.jpg scan_box=596,1286,866,1409 size=700x319
2026-12-02 12:42:19 UTC  CROP  P10 P10_c01.jpg scan_box=174,1600,380,1669 size=700x234
2026-12-02 12:42:19 UTC  CROP  P11 P11_c01.jpg scan_box=1119,1563,1232,1681 size=670x700
2026-12-02 12:42:19 UTC  CROP  P12 P12_c01.jpg scan_box=612,1812,757,1913 size=700x488
2026-12-02 12:42:19 UTC  CROP  P12 P12_c02.jpg scan_box=1017,1988,1487,2122 size=700x200 on=page.jpg
2026-12-02 12:42:20 UTC  CROP  P13 P13_c01.jpg scan_box=30,2041,118,2118 size=700x612
2026-12-02 12:43:24 UTC  READINGS  places=7 letters=14 seen_sha256=f1def09b8bc953790be27d31a88eec2fc7ca7ae8eb86a45961db0359ae45ee0c
2026-12-02 12:45:46 UTC  APPLY  places=7 changed=2 page_sha256=7752253f9f2bb58c6408aa8a3ab9bfca998176198b47104cae0386213dd37620 answers_sha256=e11f4fa8619ec7c27e4132795bb175cab2bd75cb5926f010cd3873226048a09c unknown_commands=0
2026-12-02 12:45:46 UTC  DONE  all conditions hold
2026-12-02 13:14:22 UTC  DONE  all conditions hold
```
