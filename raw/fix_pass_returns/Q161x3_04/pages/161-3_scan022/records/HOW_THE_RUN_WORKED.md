# How the run worked: Q161x3_04_161-3_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_04_161-3_022

Page: cote 161-3, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 09:18:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:49:25 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=5
2026-12-02 08:49:54 UTC  CROP  P03 P03_c01.jpg scan_box=219,123,344,180 size=700x319
2026-12-02 08:49:54 UTC  CROP  P03 P03_c02.jpg scan_box=345,101,432,147 size=700x370
2026-12-02 08:49:54 UTC  CROP  P03 P03_c03.jpg scan_box=414,124,533,183 size=700x347
2026-12-02 08:49:54 UTC  CROP  P05 P05_c01.jpg scan_box=470,179,831,294 size=700x223
2026-12-02 08:50:22 UTC  READINGS  places=2 letters=4 seen_sha256=e09205c6ba68cad80d76fdda8ee573563ea14f1ba39cf72bd2092211df111702
2026-12-02 08:50:45 UTC  APPLY  places=2 changed=1 page_sha256=19f9d581e754d79af1e8a237ee497d54b833aa1f1711b218c035a839b8b193ff answers_sha256=4e70fbd4bdba634162f8a1902ba9345d9f629d1f3e8ba95ad0f8dd40b6f55f91 unknown_commands=0
2026-12-02 08:50:45 UTC  DONE  all conditions hold
2026-12-02 09:18:13 UTC  DONE  all conditions hold
```
