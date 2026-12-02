# How the run worked: Q142s_03_142_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_03_142_024

Page: cote 142, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 15:58:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:52:41 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=19
2026-12-02 15:53:58 UTC  CROP  P07 P07_c01.jpg scan_box=156,233,224,312 size=603x700
2026-12-02 15:53:59 UTC  CROP  P20 P20_c01.jpg scan_box=885,267,1060,337 size=700x280
2026-12-02 15:53:59 UTC  CROP  P22 P22_c01.jpg scan_box=752,498,1123,602 size=700x196 on=G02
2026-12-02 15:54:00 UTC  CROP  P24 P24_c01.jpg scan_box=406,866,843,1023 size=700x251 on=G03
2026-12-02 15:54:00 UTC  CROP  P24 P24_c02.jpg scan_box=1061,862,1679,972 size=700x125 on=G03
2026-12-02 15:54:00 UTC  CROP  P25 P25_c01.jpg scan_box=913,969,1422,1054 size=700x117
2026-12-02 15:54:01 UTC  CROP  P27 P27_c01.jpg scan_box=378,1113,643,1183 size=700x185
2026-12-02 15:54:01 UTC  CROP  P30 P30_c01.jpg scan_box=1343,1399,1667,1707 size=700x665 on=G04
2026-12-02 15:54:02 UTC  CROP  P31 P31_c01.jpg scan_box=303,1548,444,1664 size=700x576
2026-12-02 15:54:02 UTC  CROP  P35 P35_c01.jpg scan_box=181,2236,598,2337 size=700x170
2026-12-02 15:54:02 UTC  CROP  P21 P21_c01.jpg scan_box=1201,250,1463,321 size=700x190 on=G01
2026-12-02 15:54:36 UTC  CROP  P25 P25_c02.jpg scan_box=1051,975,1257,1046 size=700x241
2026-12-02 15:54:36 UTC  CROP  P25 P25_c03.jpg scan_box=1173,980,1404,1046 size=700x200
2026-12-02 15:55:52 UTC  READINGS  places=8 letters=10 seen_sha256=60388d2e7e3ca190733ae03520539f5a1bdc6c7ef99692cf30d840bb34ba8a2e
2026-12-02 15:58:19 UTC  APPLY  places=8 changed=5 page_sha256=7988abdf68a1cc3bfa0ed4c0864d046feac9bab96b8f9408016874a8621c31f1 answers_sha256=2b292bb4c369bbb993572969256619a99798a034c39df1c67ba8a197faa6325d unknown_commands=1
2026-12-02 15:58:19 UTC  DONE  all conditions hold
2026-12-02 15:58:45 UTC  APPLY  places=8 changed=5 page_sha256=4c9d2df0180f1b153b8fd726b3a8e405b27cb4b8fb03f83844278797290731e2 answers_sha256=2b292bb4c369bbb993572969256619a99798a034c39df1c67ba8a197faa6325d unknown_commands=0
2026-12-02 15:58:45 UTC  DONE  all conditions hold
```
