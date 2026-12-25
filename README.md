# wafer-to-watt

Exascale could buy up to 128 GPU servers under two agreements with Compal. By November 3 it had placed a firm order for 16. Those two numbers describe the same purchase program. Adding them would overstate demand. [Exascale Form 8-K, Item 1.01](https://www.sec.gov/Archives/edgar/data/2109869/000182912626012120/exascalelabs_8k.htm)

Twelve of those servers appear to have a new owner. Exascale's November filing said 12 of the 16 were expected to go to a customer. On December 21 it named Sunon as the buyer of a 12-server cluster on matching terms, paid in full. The ledger keeps the purchase and the resale as separate edges and warns against adding them. [Exascale Form 10-Q, Note 17](https://www.sec.gov/Archives/edgar/data/2109869/000182912626012515/exascalelabs_10q.htm) · [Exascale press release, Exhibit 99.1](https://www.sec.gov/Archives/edgar/data/2109869/000118518526006164/exascaleex99-1.htm)

The [Q4 interim report](reports/2026q4-allocations.md) follows both deals. The ledger counts hardware in the unit the buyer ordered and gives each edge a source, a date and a disclosure status. Its evidence grades describe the support for the quantity and carry no prediction of delivery.

## Try it

```powershell
python -m wtw show
python -m wtw show --snapshot data/snapshots/2026q2.jsonl
python -m wtw build --quarter 2026q2
python -m wtw validate
```

The default opens the latest snapshot. The 2026 Q4 interim ledger contains two manually checked edges from Exascale's SEC filings as of December 25. The Q2 archive contains four synthetic edges and exercises the fixture parser, cross-unit ranking and inferred-quantity labels.

## Live demo

An interactive card-by-card view of the same committed snapshot:

```powershell
pip install -r requirements.txt
streamlit run streamlit_app.py
```

`streamlit_app.py` reads `data/snapshots/*.jsonl` directly (paths relative to the file,
no network, no secrets): title and caption, an illustrative-data banner for fixture
rows, edge / disclosed / inferred metrics, a flow-kind filter, a ranked edge table, and
a headline callout for the strongest edge (or the tied edges).

Deploy on Streamlit Community Cloud -> New app -> repo `AthenaTheOwl/wafer-to-watt`,
branch `main`, main file `streamlit_app.py`.

<!-- live url: https://share.streamlit.io/... (fill in after first deploy) -->

## How it connects

- [chip-supply-chain-map](https://github.com/AthenaTheOwl/chip-supply-chain-map) is the
  parent graph; this repo narrows to the accelerator-commitment edges.
- [grid-silicon](https://github.com/AthenaTheOwl/grid-silicon) scores the grid side of
  the same demand curve: phantom megawatts where this counts phantom wafers.
- [fab-risk-radar](https://github.com/AthenaTheOwl/fab-risk-radar) shares the
  evidence-pipeline pattern: every edge anchored to a source or marked inferred.

## Layout

```
src/wtw/          parser, models, report, validation, cli
data/snapshots/   dated JSONL ledgers, including the Q2 illustrative fixture
data/raw/         the synthetic 8-K fixture (other cached filings gitignored)
reports/          checked-in quarterly markdown
schemas/  specs/  decisions/  tests/  docs/
```

## Limitations

The extraction pass is not a general 8-K parser. `src/wtw/parser.py` uses the
`PATTERN` regex to extract one synthetic fixture sentence template:
`disclosed ... for ... in this fixture paragraph`, with fixed units and simple
entity names. Real 8-K prose uses varied verbs, passive constructions, tables,
legal names, and product names, so this regex would not extract those
commitments. The schema, validation, confidence-band, and report machinery are
real and independent of that fixture regex; generalized extraction is future
work.

## Method update

[October method update: Units and disclosure status define what can be aggregated](docs/commitment-units-and-status.md).

## License

MIT. See [LICENSE](LICENSE).
