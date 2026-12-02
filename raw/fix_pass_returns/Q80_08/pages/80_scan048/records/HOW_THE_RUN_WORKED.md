# How the run worked: Q80_08_80_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_08_80_048

Page: cote 80, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:24 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=21
2026-12-02 11:39:12 UTC  CROP  P01 P01_c01.jpg scan_box=759,57,922,159 size=700x438
2026-12-02 11:39:13 UTC  CROP  P02 P02_c01.jpg scan_box=860,40,991,148 size=700x577
2026-12-02 11:39:13 UTC  CROP  P03 P03_c01.jpg scan_box=1157,58,1256,133 size=700x530
2026-12-02 11:39:13 UTC  CROP  P04 P04_c01.jpg scan_box=555,236,820,353 size=700x309
2026-12-02 11:39:13 UTC  CROP  P04 P04_c02.jpg scan_box=877,229,1115,359 size=700x382
2026-12-02 11:39:14 UTC  CROP  P05 P05_c01.jpg scan_box=686,374,856,460 size=700x354
2026-12-02 11:39:14 UTC  CROP  P08 P08_c01.jpg scan_box=1170,711,1441,769 size=700x150
2026-12-02 11:39:14 UTC  CROP  P11 P11_c01.jpg scan_box=278,1013,880,1131 size=700x137
2026-12-02 11:39:14 UTC  CROP  P12 P12_c01.jpg scan_box=286,1254,371,1343 size=669x700
2026-12-02 11:39:14 UTC  CROP  P13 P13_c01.jpg scan_box=627,1235,768,1312 size=700x382
2026-12-02 11:39:15 UTC  CROP  P14 P14_c01.jpg scan_box=449,1306,924,1435 size=700x190
2026-12-02 11:39:15 UTC  CROP  P14 P14_c02.jpg scan_box=459,1556,1075,1698 size=700x161
2026-12-02 11:39:15 UTC  CROP  P16 P16_c01.jpg scan_box=1135,1832,1230,1891 size=700x435
2026-12-02 11:39:15 UTC  CROP  P19 P19_c01.jpg scan_box=1157,2100,1235,2144 size=700x395
2026-12-02 11:39:16 UTC  CROP  P20 P20_c01.jpg scan_box=1070,2187,1142,2233 size=700x447
2026-12-02 11:39:56 UTC  READINGS  places=13 letters=26 seen_sha256=54d48680b76bbb24d1565300f5b01dcd44f7ef08f76e72eb402fdfa5f6bb21e5
2026-12-02 11:41:44 UTC  APPLY  places=13 changed=3 page_sha256=71d894f89a7826ba3586a8ff77582c8bd934a7fbb7b2f249dfc346391a2eb3c0 answers_sha256=feab1244a4fb277f77758d09f5644e9aaf83841317bed1726bb8ab577825d803 unknown_commands=0
2026-12-02 11:41:45 UTC  DONE  all conditions hold
2026-12-02 12:10:03 UTC  APPLY  places=13 changed=3 page_sha256=71d894f89a7826ba3586a8ff77582c8bd934a7fbb7b2f249dfc346391a2eb3c0 answers_sha256=e76fead95c8bb0767581567faffacd44cc78081b059c710f386645d9ea78e494 unknown_commands=0
2026-12-02 12:10:04 UTC  DONE  all conditions hold
2026-12-02 12:10:47 UTC  DONE  all conditions hold
```
