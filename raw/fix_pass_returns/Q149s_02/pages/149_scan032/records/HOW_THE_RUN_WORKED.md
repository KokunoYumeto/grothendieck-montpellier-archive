# How the run worked: Q149s_02_149_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_02_149_032

Page: cote 149, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 15:54:25 UTC.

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
| a letter | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:51:40 UTC  PLACES  places=3 pictures=4 his=0 placed_by_map=13
2026-12-02 15:52:30 UTC  CROP  P01 P01_c01.jpg scan_box=463,726,802,829 size=700x213
2026-12-02 15:52:30 UTC  CROP  P01 P01_c02.jpg scan_box=787,644,1261,752 size=700x159
2026-12-02 15:52:30 UTC  CROP  P05 P05_c01.jpg scan_box=480,1432,625,1522 size=700x434
2026-12-02 15:52:31 UTC  CROP  X01 X01_c01.jpg scan_box=1473,2208,1655,2335 size=700x488 on=G04
2026-12-02 15:52:31 UTC  CROP  X01 X01_c02.jpg scan_box=1040,1992,1211,2053 size=700x250 on=G04
2026-12-02 15:53:26 UTC  READINGS  places=3 letters=4 seen_sha256=391af87f9a01833ace1992f2a2d3d88a45c717242838ba14dd9f543dac33421e
2026-12-02 15:54:25 UTC  APPLY  places=3 changed=0 page_sha256=9dd19b6eba0c27cf814fcbafca45919abfa5701566f8ab9cd5a87756df75d63f answers_sha256=614e1967d7ea5fe12831ebf57b1e894f568972fe9d444f5c35ef57ef5411b26b unknown_commands=0
2026-12-02 15:54:25 UTC  DONE  all conditions hold
```
