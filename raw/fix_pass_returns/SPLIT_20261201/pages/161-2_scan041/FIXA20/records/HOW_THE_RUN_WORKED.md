# How the run worked: FIXA20_161-2_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA20_161-2_041

Page: cote 161-2, scan 41. Written by tools/done.py from out/progress.log, 2026-12-01 15:56:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:50:02 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-01 15:50:32 UTC  CROP  P01 P01_c01.jpg scan_box=849,1639,1218,1749 size=700x209
2026-12-01 15:50:32 UTC  CROP  P01 P01_c02.jpg scan_box=487,1638,870,1744 size=700x194
2026-12-01 15:50:32 UTC  CROP  P01 P01_c03.jpg scan_box=121,1636,529,1747 size=700x190
2026-12-01 15:51:09 UTC  READINGS  places=1 letters=2 seen_sha256=24a9d5838988cedc2aab88edc6c8cb5682be166b90855ebf5f2722ed89972eda
2026-12-01 15:51:36 UTC  APPLY  places=1 changed=1 page_sha256=221b57f7238f8f0d21e08521ad6beb7c2732d187b0afd80a1f1656e462c93aa4 answers_sha256=e019c177b21ca0f8276f01a4da06ba9e1c4d80ebe4fc5686facefd5b00da78de unknown_commands=0
2026-12-01 15:51:38 UTC  DONE  all conditions hold
2026-12-01 15:56:42 UTC  DONE  all conditions hold
```
