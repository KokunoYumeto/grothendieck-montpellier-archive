# How the run worked: Q134x2_16_134-2_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_16_134-2_026

Page: cote 134-2, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: X03 (none (G05 x1.00)).

## The log

```
2026-12-02 12:26:40 UTC  PLACES  places=12 pictures=9 his=0 placed_by_map=40
2026-12-02 12:27:52 UTC  CROP  P01 P01_c01.jpg scan_box=739,28,868,108 size=700x434 on=page.jpg
2026-12-02 12:27:52 UTC  CROP  P02 P02_c01.jpg scan_box=1120,116,1217,166 size=700x361
2026-12-02 12:27:52 UTC  CROP  P04 P04_c01.jpg scan_box=1493,217,1588,277 size=700x442
2026-12-02 12:27:53 UTC  CROP  P08 P08_c01.jpg scan_box=807,544,924,595 size=700x305
2026-12-02 12:27:53 UTC  CROP  P13 P13_c01.jpg scan_box=391,809,454,871 size=700x689
2026-12-02 12:27:53 UTC  CROP  P16 P16_c01.jpg scan_box=1055,809,1113,863 size=700x652
2026-12-02 12:27:53 UTC  CROP  P17 P17_c01.jpg scan_box=580,954,684,1020 size=700x444
2026-12-02 12:27:53 UTC  CROP  P21 P21_c01.jpg scan_box=1042,1123,1272,1177 size=700x164
2026-12-02 12:27:54 UTC  CROP  P22 P22_c01.jpg scan_box=1229,1156,1340,1244 size=700x555
2026-12-02 12:27:54 UTC  CROP  P25 P25_c01.jpg scan_box=235,1394,301,1448 size=700x573
2026-12-02 12:27:54 UTC  CROP  P33 P33_c01.jpg scan_box=572,1767,647,1815 size=700x448
2026-12-02 12:27:54 UTC  CROP  P41 P41_c01.jpg scan_box=29,1166,251,1569 size=386x700 on=G06
2026-12-02 12:29:16 UTC  READINGS  places=12 letters=12 seen_sha256=45afb0d21dc3c9300238999bde76635e3bbe4d5faf526a6809721b9795538c2e
2026-12-02 12:31:50 UTC  CROP  X01 X01_c01.jpg scan_box=636,280,987,343 size=700x126 on=G02
2026-12-02 12:31:50 UTC  CROP  X02 X02_c01.jpg scan_box=1378,1214,1483,1303 size=700x593 on=G05
2026-12-02 12:33:46 UTC  APPLY  places=12 changed=14 page_sha256=37d2c7036da97f04110f0861ee3b176632a93872545f567ac03527ff9c5be06d answers_sha256=782a78ed6688980983c1ae44f62054746cf7bf5d2440252dd41f90cd5567baea unknown_commands=0
2026-12-02 12:33:46 UTC  DONE  all conditions hold
2026-12-02 12:59:12 UTC  DONE  all conditions hold
```
