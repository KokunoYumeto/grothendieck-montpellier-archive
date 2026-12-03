# How the run worked: Q63_01_63_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63_01_63_038

Page: cote 63, scan 38. Written by tools/done.py from out/progress.log, 2026-12-03 08:26:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:17:15 UTC  PLACES  places=3 pictures=4 his=0 placed_by_map=26
2026-12-03 08:18:00 UTC  CROP  P02 P02_c01.jpg scan_box=686,337,1005,431 size=700x206
2026-12-03 08:18:00 UTC  CROP  P02 P02_c02.jpg scan_box=819,406,1224,500 size=700x162
2026-12-03 08:18:01 UTC  CROP  P19 P19_c01.jpg scan_box=685,1688,1277,1766 size=700x92
2026-12-03 08:18:01 UTC  CROP  P23 P23_c01.jpg scan_box=626,1957,766,2029 size=700x360
2026-12-03 08:18:01 UTC  CROP  X01 X01_c01.jpg scan_box=1127,1561,1280,1677 size=700x531 on=G03
2026-12-03 08:18:34 UTC  READINGS  places=3 letters=3 seen_sha256=77adf52d5b5971b7ab9882a433c8f8fe233ee2df54c63600941f4a7f02069f8a
2026-12-03 08:19:42 UTC  APPLY  places=3 changed=2 page_sha256=46b93aeb53df3ba94a0cd7806a752bda1200ae9b0d6a6c8b7737971d68cef528 answers_sha256=a5ae194667b0942f9369a5f4b3f97e653fba355b90245f3af393a80af31f191b unknown_commands=0
2026-12-03 08:19:42 UTC  DONE  all conditions hold
2026-12-03 08:26:39 UTC  DONE  all conditions hold
```
