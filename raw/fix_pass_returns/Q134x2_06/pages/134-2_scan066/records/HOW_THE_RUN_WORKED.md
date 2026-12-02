# How the run worked: Q134x2_06_134-2_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_06_134-2_066

Page: cote 134-2, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 13:45:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| PLAIN | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:16:38 UTC  PLACES  places=5 pictures=6 his=1 placed_by_map=18
2026-12-02 13:17:59 UTC  CROP  P01 P01_c01.jpg scan_box=781,188,908,257 size=700x380
2026-12-02 13:17:59 UTC  CROP  P01 P01_c02.jpg scan_box=899,335,1022,401 size=700x376
2026-12-02 13:17:59 UTC  CROP  P06 P06_c01.jpg scan_box=234,647,836,759 size=700x130
2026-12-02 13:18:00 UTC  CROP  P11 P11_c01.jpg scan_box=1216,988,1296,1053 size=700x569
2026-12-02 13:18:00 UTC  CROP  P17 P17_c01.jpg scan_box=793,1607,945,1683 size=700x350
2026-12-02 13:18:00 UTC  CROP  P25 P25_c01.jpg scan_box=0,501,315,897 size=557x700 on=page.jpg
2026-12-02 13:18:00 UTC  CROP  X01 X01_c01.jpg scan_box=243,620,483,677 size=700x166 on=G02
2026-12-02 13:19:12 UTC  READINGS  places=5 letters=10 seen_sha256=a8bd7fe452c2f4871e090e499af03b744ac784dc3aad71a43b08a58e989dbe9b
2026-12-02 13:21:03 UTC  CROP  P11 P11_c02.jpg scan_box=480,1608,544,1668 size=700x656 on=G05
2026-12-02 13:22:11 UTC  APPLY  places=5 changed=6 page_sha256=d5b3d3719dc5b4cf548665f5ac6b39b71776e6fc936fe586e40308423df5d997 answers_sha256=cde6403296df5da7c52008d10e170a32cff1e460aaac7a4276759900ad1a1414 unknown_commands=0
2026-12-02 13:22:11 UTC  DONE  all conditions hold
2026-12-02 13:45:18 UTC  DONE  all conditions hold
```
