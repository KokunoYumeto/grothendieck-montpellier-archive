# How the run worked: Q31_10_31_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_10_31_036

Page: cote 31, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 13:35:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |

| confidence | places |
|---|---|
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:13:43 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=28
2026-12-02 13:14:58 UTC  CROP  P01 P01_c01.jpg scan_box=278,384,825,480 size=700x123
2026-12-02 13:14:58 UTC  CROP  P03 P03_c01.jpg scan_box=1257,603,1585,698 size=700x203
2026-12-02 13:14:58 UTC  CROP  P06 P06_c01.jpg scan_box=730,873,813,955 size=700x692
2026-12-02 13:14:58 UTC  CROP  P08 P08_c01.jpg scan_box=1452,820,1581,941 size=700x657 on=G01
2026-12-02 13:14:58 UTC  CROP  P14 P14_c01.jpg scan_box=747,1215,860,1316 size=700x626
2026-12-02 13:14:59 UTC  CROP  P22 P22_c01.jpg scan_box=489,1764,946,1857 size=700x142
2026-12-02 13:14:59 UTC  CROP  P26 P26_c01.jpg scan_box=934,1974,1300,2068 size=700x180
2026-12-02 13:15:51 UTC  READINGS  places=7 letters=14 seen_sha256=b2329d5380df5612d4d365c55ff503c517a32ebdb8eb6f466ae286b651b00dc6
2026-12-02 13:17:13 UTC  CROP  P04 P04_c01.jpg scan_box=217,895,607,985 size=700x162 on=G01
2026-12-02 13:17:13 UTC  CROP  P25 P25_c01.jpg scan_box=526,1996,820,2086 size=700x214 on=G03
2026-12-02 13:18:27 UTC  APPLY  places=7 changed=2 page_sha256=340e2f2999df87612c862555f4c72c346eec39e811e22256cc62ca927a34af18 answers_sha256=232d94d70d0365910a4ce635f2c05f677a242571718802e6a5086b1ead9b6264 unknown_commands=0
2026-12-02 13:18:27 UTC  DONE  all conditions hold
2026-12-02 13:33:33 UTC  DONE  all conditions hold
2026-12-02 13:34:32 UTC  DONE  all conditions hold
2026-12-02 13:35:00 UTC  DONE  all conditions hold
```
