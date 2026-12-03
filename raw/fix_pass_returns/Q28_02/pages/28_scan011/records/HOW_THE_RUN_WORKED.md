# How the run worked: Q28_02_28_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q28_02_28_011

Page: cote 28, scan 11. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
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
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:49 UTC  PLACES  places=3 pictures=2 his=0 placed_by_map=3
2026-12-03 15:41:37 UTC  CROP  P02 P02_c01.jpg scan_box=525,149,665,225 size=700x380
2026-12-03 15:41:37 UTC  CROP  P02 P02_c02.jpg scan_box=758,125,978,215 size=700x286
2026-12-03 15:41:38 UTC  CROP  P03 P03_c01.jpg scan_box=241,578,420,694 size=700x454
2026-12-03 15:41:38 UTC  CROP  P03 P03_c02.jpg scan_box=421,589,990,684 size=700x117
2026-12-03 15:41:38 UTC  CROP  P03 P03_c03.jpg scan_box=960,653,1331,746 size=700x175
2026-12-03 15:41:38 UTC  CROP  P03 P03_c04.jpg scan_box=1380,650,1603,738 size=700x276
2026-12-03 15:42:51 UTC  READINGS  places=3 letters=6 seen_sha256=5b8337512f74e83ce951a38cd4b6350a892c23b299ffe70c092c576077fc1e5c
2026-12-03 15:44:25 UTC  APPLY  places=3 changed=2 page_sha256=8746780849edd978b342b4dd25d12e75033c4edd2e1718f159186a13c0313595 answers_sha256=4bd04a99f68b35dcdc41f94c1eb0a47f2ad55bbc1f477f609e2d2294afa5f2a1 unknown_commands=0
2026-12-03 15:44:26 UTC  DONE  all conditions hold
2026-12-03 15:48:43 UTC  APPLY  places=3 changed=2 page_sha256=8746780849edd978b342b4dd25d12e75033c4edd2e1718f159186a13c0313595 answers_sha256=4bd04a99f68b35dcdc41f94c1eb0a47f2ad55bbc1f477f609e2d2294afa5f2a1 unknown_commands=0
2026-12-03 15:48:43 UTC  DONE  all conditions hold
2026-12-03 16:03:31 UTC  DONE  all conditions hold
```
