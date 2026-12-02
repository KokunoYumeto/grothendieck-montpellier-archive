# How the run worked: Q93_28_93_104

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_28_93_104

Page: cote 93, scan 104. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:07:48 UTC  PLACES  places=3 pictures=1 his=0 placed_by_map=3
2026-12-02 12:11:11 UTC  CROP  P01 P01_c01.jpg scan_box=270,152,386,215 size=700x380
2026-12-02 12:11:12 UTC  CROP  P02 P02_c01.jpg scan_box=836,137,1067,217 size=700x242
2026-12-02 12:11:12 UTC  CROP  P03 P03_c01.jpg scan_box=482,219,636,282 size=700x286
2026-12-02 12:12:05 UTC  READINGS  places=3 letters=6 seen_sha256=1bdffc548eea40de635620ae82810aa05c94bc3fb74142a3f92efc0fb498d38b
2026-12-02 12:12:22 UTC  CROP  X01 X01_c01.jpg scan_box=259,71,560,141 size=700x163 on=G01
2026-12-02 12:13:45 UTC  APPLY  places=3 changed=1 page_sha256=77ecedd6abab515177b07382c0f30a633904012ccda30aecb536fa0751fb4573 answers_sha256=3f115d74287b4fd1efebe30682a8d0aee4950e20216db7e21dffc41a89c7f136 unknown_commands=0
2026-12-02 12:13:46 UTC  DONE  all conditions hold
2026-12-02 12:17:24 UTC  DONE  all conditions hold
2026-12-02 12:19:22 UTC  DONE  all conditions hold
```
