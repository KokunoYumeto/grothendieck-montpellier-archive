# Exact stable-graph computation

The companion `stable_graphs_fresh_enumerator.py` is copied byte for byte from the existing TOME_V code. Its original authored date and docstring remain intact. The current standalone writer replayed it; that replay is not a new independent derivation.

From the paper directory, a single case is run as follows:

```sh
python code/stable_graphs_fresh_enumerator.py 1 4 /path/to/graph_1_4.json
```

The three arguments are the genus, the number of labelled legs, and the output filename. The exact ten original JSON outputs are in `records/computations/`. `REPLAY_RECEIPT.json` records the successful current replay, input hashes, graph counts, layers by edge number, and failed common-refinement pairs. It also records the initial Python tuple/list representation diagnostic and the exact serialization comparison that resolves it without changing mathematical data.

The method starts from the single vertex of the prescribed genus and reverses the two elementary contractions: it creates a loop by reducing vertex weight or splits a vertex and distributes weight, old flags and individually labelled legs. It keeps stable outputs, identifies only isomorphisms preserving weights and leg labels, and computes all elementary contractions and their transitive closure. The bounds proved in the paper make the enumeration finite. It then tests every pair with a common refinement and the required universal property of a meet. The printed all-genus hand proof is retained in full; the finite calculation is an additional check of the ten stated cases.

The exact code SHA256 is `96a9e90074c6441bd095cf145cbaf84d74753efa27d038b3ff9576256075fc88`.
