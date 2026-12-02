# How the run worked: Q31_07_31_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_07_31_088

Page: cote 31, scan 88. Written by tools/done.py from out/progress.log, 2026-12-02 13:40:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:49:04 UTC  PLACES  places=6 pictures=6 his=0 placed_by_map=6
2026-12-02 12:53:29 UTC  CROP  P01 P01_c01.jpg scan_box=1266,1966,1434,2033 size=700x279 on=G06
2026-12-02 12:53:29 UTC  CROP  P01 P01_c02.jpg scan_box=950,1756,1166,1817 size=700x198 on=G06
2026-12-02 12:53:30 UTC  CROP  P02 P02_c01.jpg scan_box=1122,1668,1217,1737 size=700x508 on=G05
2026-12-02 12:53:31 UTC  CROP  P02 P02_c02.jpg scan_box=577,1311,809,1378 size=700x202 on=G03
2026-12-02 12:53:32 UTC  CROP  P03 P03_c01.jpg scan_box=506,1084,794,1175 size=700x221 on=G03
2026-12-02 12:53:32 UTC  CROP  P04 P04_c01.jpg scan_box=1119,849,1221,921 size=700x494 on=G02
2026-12-02 12:53:33 UTC  CROP  P04 P04_c02.jpg scan_box=145,784,358,851 size=700x220 on=G02
2026-12-02 12:53:34 UTC  CROP  P05 P05_c01.jpg scan_box=654,577,772,634 size=700x338 on=G02
2026-12-02 12:53:34 UTC  CROP  P06 P06_c01.jpg scan_box=239,285,316,354 size=700x627 on=G01
2026-12-02 12:55:26 UTC  CROP  P03 P03_c02.jpg scan_box=1209,1081,1434,1143 size=700x193 on=G03
2026-12-02 12:56:30 UTC  READINGS  places=6 letters=12 seen_sha256=fbd96e4c1bfd9cddaae86a4888166d01bc0999c6db283fc612ae65aa346b0c96
2026-12-02 13:01:36 UTC  APPLY  places=6 changed=4 page_sha256=03b673ee4fc22785f604716fde473043febe5a16abab81f5c4f2e871a9593616 answers_sha256=c367eb579d06669b687e35c2f1e25dc407918281923f2ee9d4c1e0431104cf92 unknown_commands=0
2026-12-02 13:01:37 UTC  DONE  all conditions hold
2026-12-02 13:40:54 UTC  DONE  all conditions hold
```
