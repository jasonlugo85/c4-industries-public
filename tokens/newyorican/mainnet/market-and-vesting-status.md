# NewYorican (NYCOQ): market and vesting verification

**Financial snapshot: December 11, 2026, approximately 11:40–11:43 p.m. Eastern. Provider review history checked at 11:52 p.m. Eastern.** This is a verification record, not a live price feed. The [machine-readable snapshot](verification-2026-12-11.json) records exact quantities, timestamps and sources.

## Corrected findings

NYCOQ has working quote routes through its existing Orca pool. Repeated checks of Jupiter's current Swap V2 API returned buy and sell quotes. The legacy V1 checks were inconsistent; a `TOKEN_NOT_TRADABLE` response from one endpoint does not establish that the token cannot be quoted elsewhere. The current quote path is `GET https://api.jup.ag/swap/v2/order` without a `taker` wallet. This returns a quote only, with `transaction: null`. See [Jupiter's current documentation](https://developers.jup.ag/docs/swap).

The first reserve installment has already vested. **33,220.630804 NYCOQ is claimable and unclaimed. A further 864,074.508492 NYCOQ remains unvested.** The two contracts still hold a combined **897,295.139296 net beneficiary allocation**. These quantities must not all be described as currently locked or independently distributed.

All currently observed active Orca liquidity is in one permanently locked position. The lock configuration, exact position, frozen position NFT and liquidity totals were checked on finalized chain state. This protects the existing liquidity position from principal withdrawal; it does not create additional market depth or guarantee a price.

The [project's dated provider record](https://newyorican-c4-industries-26.pages.dev/status/) reports that Blockaid changed its own classification to **Benign on November 26, 2026** and closed that review. This is a dated provider decision, not a new live rescan or a verification badge from every service. Jupiter's public metadata response still shows the historical NYR ticker and older artwork. That indexer display differs from the correct immutable NYCOQ metadata on chain.

## Jupiter review decisions

The live public submission history supersedes earlier pending-status notes. Jupiter rejected the existing **metadata request on November 26, 2026**, with the reason **Low trading activity**. It rejected the **verification request on November 30, 2026**, with the reason **Below Thresholds**. The existing metadata submission already contained the correct NYCOQ ticker, current artwork, website and description. Re-entering those same fields is not a demonstrated remedy for these review decisions.

The dashboard continues to show Not Verified, Low Liquidity and Low Organic Activity warnings. These provider decisions are separate from the successful current Swap V2 quotes. No duplicate application, payment, manufactured trading activity or provider message was made. See the [metadata review audit log](https://verified.jup.ag/tokens/browse?tab=metadata&metadataSearch=BW3B9kbJCLcHET2vFN3bbhobPmNsNYqGi7dKMTwASeh1) and [verification review audit log](https://verified.jup.ag/tokens/browse?verificationSearch=BW3B9kbJCLcHET2vFN3bbhobPmNsNYqGi7dKMTwASeh1). These are dated observations, not a promise that a provider will accept a future request.

## Indicative valuation and quoted amounts

The verified pool price is **200,000 NYCOQ per SOL** (0.000005 SOL per NYCOQ). At the SOL reference price of about **$57.90** (full-precision $57.897156830712426 used for the calculations), the pool-implied mark is approximately **$0.0002894858 per token**, giving **$289.49 for the entire 1,000,000-token supply**. This full-supply mark is not a realizable sale value or the owner's cash balance.

The pool contains **0.505550836 SOL** and **100,999.999926 NYCOQ**. Its SOL side is worth approximately **$29.27** at this reference price. Marking both sides at the pool price gives about **$58.51**, but only the SOL side represents SOL held in that pool. The native pool fee is 1%.

| Alternative NYCOQ sell quantity | Quote output | Estimated USD output |
| --- | ---: | ---: |
| 1,000.000000 | 0.00489705 SOL | $0.28 |
| 10,000.000000 | 0.045036073 SOL | $2.61 |
| 33,220.630804 | 0.123924423 SOL | $7.17 |

These are separate alternative quote sizes. They are not additive or a sequence of executed sales. The quotes include Jupiter's returned 10-basis-point platform fee and reflect the routed pool output. Wallet-specific network, priority, account and vesting-claim costs were not established. The claimable tranche must first be claimed before a wallet could spend it. No claim or sale was performed.

Jupiter returned an unusable USD-based `priceImpact` field while its input-token USD value was zero/unpriced. That field is intentionally not shown as measured market impact. Missing token-price and volume entries are treated as unknown, not zero. See [Jupiter's price-data limitations](https://developers.jup.ag/docs/price).

## Vesting and beneficial ownership

| Measure | Founder, NYCOQ | Reserve, NYCOQ | Combined, NYCOQ |
| --- | ---: | ---: | ---: |
| Net beneficiary allocation | 100,000.000000 | 797,295.139296 | 897,295.139296 |
| Vested and claimable | 0 | 33,220.630804 | 33,220.630804 |
| Withdrawn | 0 | 0 | 0 |
| Still unvested | 100,000.000000 | 764,074.508492 | 864,074.508492 |
| Gross escrow balance | 100,190.000000 | 798,810.000060 | 899,000.000060 |

The gross escrows include **1,704.860764 NYCOQ of unpaid Streamflow fees**, outside the net beneficiary allocation. Both streams name the same issuer wallet as beneficiary, representing approximately 89.73% of total supply as a net allocation. Four funded token accounts were found, but two are vesting escrows, one is the pool vault and one is issuer dust. This is not evidence of four independent investors. The five accounts, including one zero-balance account, reconcile exactly to the 1,000,000-token supply.

- [Founder contract](https://explorer.solana.com/address/AsYE9Q3xXGwhNDjDTfpwjWgokvdaesg5jYpwryy7vjTp): first release November 4, 2027, at 7:28:33 p.m. Eastern Daylight Time.
- [Reserve contract](https://explorer.solana.com/address/AJUkkKHPPpyZJmDACU3pt13BQJ54c5V8XZo9jPmrxhC1): first installment became claimable December 5, 2026, at 8:59:56 a.m. Eastern Standard Time. The next is January 4, 2027, at 6:35:56 p.m. Eastern Standard Time.
- The reserve address ends in **C1**; omitting these final characters produces an invalid address.
- Both schedules use fixed 2,626,560-second periods (30.4 days), not calendar months. Automatic withdrawal, cancellation, transfer, top-up, pause and rate-change options are disabled in the verified contracts.

## Identity, metadata and controls

| Field | Verified value |
| --- | --- |
| Network | Solana mainnet-beta |
| Name and ticker | NewYorican / NYCOQ |
| Mint | `BW3B9kbJCLcHET2vFN3bbhobPmNsNYqGi7dKMTwASeh1` |
| Supply / decimals | 1,000,000 / 6 |
| Mint and freeze authorities | Both absent |
| Metadata data mutability | False |
| Recorded update authority | Remains recorded; not described as revoked |
| Orca liquidity lock | Permanent; covers all currently observed active liquidity |

The live IPFS metadata document is accessible and matches the [canonical metadata-v3.json mirror](metadata-v3.json) byte for byte (SHA-256 `14cdabc207e6bfc6310ace59f9a2b524ba18125a5079c3cf62d884a7c87c85a9`). The live approved token artwork also matches its recorded hash. [Versions 1 and 2 remain historical](README.md) and must not be relabeled or overwritten as current metadata. No mint, authority, vesting or liquidity modification was indicated by these checks.

## Repeat a quote safely

The [read-only quote helper](tools/quote_nycoq_readonly.py) uses standard Python libraries, the exact mint, six-decimal token units and the current V2 endpoint. It omits a taker wallet, validates the returned mint/amount and refuses a response containing a transaction. It makes no signing or execution calls.

```bash
python3 tools/quote_nycoq_readonly.py --tokens 1000 10000
```

The helper respects Jupiter's documented keyless rate limit. Quote output is temporary evidence, not a promise of future execution. A metadata/display update and a verification badge are separate provider decisions. The existing free requests were reviewed and are rejected for the reasons above; paid Express review is not needed to obtain the quotes above.

## Primary evidence

- [Mint](https://explorer.solana.com/address/BW3B9kbJCLcHET2vFN3bbhobPmNsNYqGi7dKMTwASeh1) and [Orca pool](https://www.orca.so/pools/CrFnt7YUGFL9WAzrFZKMMqMpGoyc7iGYfKh49RUB6SWF).
- [Permanent lock configuration](https://explorer.solana.com/address/E3VbLFsHhHw3d3pjA3rPSxWVoHNTKCaBkjaY7JWcyiEB).
- [Pinned Orca lock definition](https://raw.githubusercontent.com/orca-so/whirlpools/044d08286c12eff1948b78f8cb692bb9e05ebdcd/programs/whirlpool/src/state/lock_config.rs).
- [Pinned Streamflow account layout](https://raw.githubusercontent.com/streamflow-finance/js-sdk/06daf1a7d29f7493b2a27f1f81480680c6355ffb/packages/stream/solana/layout.ts) and [unlock calculation](https://raw.githubusercontent.com/streamflow-finance/js-sdk/06daf1a7d29f7493b2a27f1f81480680c6355ffb/packages/stream/solana/contractUtils.ts).
- [Jupiter Swap V2](https://developers.jup.ag/docs/swap), [price-data limitations](https://developers.jup.ag/docs/price), and [standard/free metadata review](https://developers.jup.ag/docs/tokens/verification).

This review verifies account states and data reconciliation. It does not constitute a full deployed-program security audit. NYCOQ carries no company ownership, dividends, revenue share, redemption rights or guaranteed returns.
