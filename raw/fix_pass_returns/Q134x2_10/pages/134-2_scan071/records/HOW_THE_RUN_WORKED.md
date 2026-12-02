# How the run worked: Q134x2_10_134-2_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_10_134-2_071

Page: cote 134-2, scan 71. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:05:28 UTC  PLACES  places=5 pictures=7 his=0 placed_by_map=29
2026-12-02 13:06:19 UTC  CROP  P06 P06_c01.jpg scan_box=310,1315,520,1369 size=700x180
2026-12-02 13:06:19 UTC  CROP  P11 P11_c01.jpg scan_box=1278,1488,1624,1568 size=700x162
2026-12-02 13:06:19 UTC  CROP  P14 P14_c01.jpg scan_box=486,1548,740,1637 size=700x245
2026-12-02 13:06:19 UTC  CROP  P20 P20_c01.jpg scan_box=784,1703,1050,1780 size=700x203
2026-12-02 13:06:19 UTC  CROP  P29 P29_c01.jpg scan_box=357,2020,487,2109 size=700x479
2026-12-02 13:07:11 UTC  CROP  X01 X01_c01.jpg scan_box=539,1636,764,1718 size=700x255 on=G05
2026-12-02 13:07:11 UTC  READINGS  places=5 letters=10 seen_sha256=bd155ee6f287e5a65688826bfd260856025d9307b96bee8be265a751450ad8b8
2026-12-02 13:08:28 UTC  APPLY  places=5 changed=1 page_sha256=f60947e9c9e77bc851e20a3fa513b97bd515ef157d7884e7428a99903ac81ebb answers_sha256=c41f1f65aa142c3d5661a1c9e985fbfab98fee976647e2b2661dd65c0e47be05 unknown_commands=0
2026-12-02 13:08:28 UTC  DONE  all conditions hold
2026-12-02 13:23:56 UTC  DONE  all conditions hold
```
