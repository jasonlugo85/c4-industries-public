# NewYorican mainnet metadata

NewYorican's current mainnet symbol is **NYCOQ**. Earlier files use the historical **NYR** symbol for the same mint.

Use [metadata-v3.json](metadata-v3.json) as the canonical repository mirror. It is an exact byte-for-byte copy of the [live IPFS metadata document](https://crimson-worried-guan-171.mypinata.cloud/ipfs/bafkreiauzwv4eb7gx7ddccwolh42fnjeximbewsqphb46ywyqst4q7efve) referenced by the token's on-chain metadata account. The IPFS URL remains the on-chain URI; adding this repository mirror does not change the token.

## December 11, 2026 verification update

The [dated market and vesting verification](market-and-vesting-status.md) updates the current custody and release figures, confirms the permanent LP lock, and documents working Jupiter Swap V2 quote routes. It distinguishes indicative valuation from quoted sale proceeds and preserves the historical metadata records below. The [structured snapshot](verification-2026-12-11.json) contains the exact amounts, observation times and source links.

## Version status

| File | Status | Contents |
| --- | --- | --- |
| [metadata-v3.json](metadata-v3.json) | **Canonical repository mirror of live metadata** | NYCOQ symbol, approved corrected v3 artwork through IPFS, current Cloudflare project URL, and the complete community-token rights limitations. |
| [metadata-v1.json](metadata-v1.json) | Historical NYR metadata | Approved v3 artwork through GitHub Pages, historical NYR symbol, and Discord external URL. This is not the current on-chain URI. |
| [metadata-v2.json](metadata-v2.json) | Historical NYR review proposal | Older v2 artwork pinned to a commit under the devnet directory, historical NYR symbol, and the earlier ChatGPT project URL. This is not the current on-chain URI. |

Versions 1 and 2 are preserved unchanged for provenance. Their version numbers do not establish the current live metadata. The `devnet` segment in an image URL identifies an asset-storage path; it does not determine the token's network.

## Verified mainnet identity

| Field | Value |
| --- | --- |
| Network | Solana mainnet-beta |
| Mint | `BW3B9kbJCLcHET2vFN3bbhobPmNsNYqGi7dKMTwASeh1` |
| Mint program | Original SPL Token Program |
| Metaplex metadata account | `Dph41agNyjK6a2jHj8RzgppYsaq6Vpgs6XELcBbMo82A` |
| Name / current symbol | NewYorican / NYCOQ |
| Metadata data mutability | `isMutable: false` |
| Recorded metadata update authority | `6vANPEJEgRKAyn37nJL5pzLA7jyjKpUDX2VJwVXgCFuG` |
| Project URL recorded in live metadata | <https://newyorican-c4-industries-26.pages.dev/> |

This record is based on a finalized mainnet account read on **November 11, 2026, at 09:45:18 EST (14:45:18 UTC), slot 468161581**. The [metadata account](https://explorer.solana.com/address/Dph41agNyjK6a2jHj8RzgppYsaq6Vpgs6XELcBbMo82A) identifies the same [mint](https://explorer.solana.com/address/BW3B9kbJCLcHET2vFN3bbhobPmNsNYqGi7dKMTwASeh1).

The metadata data fields are immutable. The update-authority address remains recorded and should not be described as revoked. Metadata mutability is separate from the mint and freeze authorities, which were absent in the verified mint snapshot. See the [Solana metadata account model](https://solana.com/docs/tokens/metaplex) and [Metaplex update requirements](https://www.metaplex.com/docs/tokens/update-token).

## Integrity and approved artwork

The canonical metadata mirror is **1,148 bytes**, including its original CRLF line endings. Its SHA-256 is:

```text
14cdabc207e6bfc6310ace59f9a2b524ba18125a5079c3cf62d884a7c87c85a9
```

The raw-block CID in the live metadata URI encodes this same digest. Preserve the file bytes when retaining an exact mirror; reformatting JSON can change the hash without changing its decoded values.

Both `image` and `properties.files[0].uri` reference the [live v3 token icon](https://crimson-worried-guan-171.mypinata.cloud/ipfs/bafybeiafopsxxaov4j65oood6mh6anp5h52pxefgi5hxw4hm4tvt7qui2i). Its downloaded bytes exactly match the [completed approved repository artwork](https://raw.githubusercontent.com/jasonlugo85/c4-industries-public/ceb3955de507064114b1e0652c63cbcdad43c3db/tokens/newyorican/mainnet/newyorican-coqui-domino-v3.png): a 1254 by 1254 RGBA PNG, 977,810 bytes, with SHA-256:

```text
a321f77cff422e5d73e371bc748852379a7a4f86cfd52cfa2854c92f4146a97a
```

Commit [`ceb3955d`](https://github.com/jasonlugo85/c4-industries-public/commit/ceb3955de507064114b1e0652c63cbcdad43c3db) completed the PNG bytes after the initial approved-artwork update. The [campaign poster](../brand/newyorican-domino-poster-v3.png) is a separate promotional asset and is not the token icon.

## On-chain history

| Event | Time, Eastern | Evidence |
| --- | --- | --- |
| Set NYCOQ symbol and current IPFS metadata URI | November 4, 2026, 23:35:29 EST | [Successful transaction](https://explorer.solana.com/tx/59qbfAF6p8UhMn8fDjadFmg34dJEUgzUQZSvCVRmGsEikPgiAcNRQ5VL6gnzfvZWs2r4K5FdThu8bEwuM6W5Mgfm), slot 465572443. |
| Set metadata `isMutable` to `false` | November 5, 2026, 18:11:26 EST | [Successful transaction](https://explorer.solana.com/tx/4t911KHsvTYgqmAjeWZxbfN69S4GNFpkkpiy1LzXN7GJPAi7wF4NA4TCahm46Jk2i8Se3GksmiLrrynTFZjxprcm), slot 465885835. |

## Token purpose and limitations

The description is preserved verbatim across the historical files and the live metadata mirror:

> NewYorican is a community token celebrating the Puerto Rican community in New York and the connection between New York and Puerto Rico. The token provides no company ownership, revenue-sharing, dividend, redemption or guaranteed-return rights. Any future financial instrument would require separate terms and review.

The `Financial rights` attribute remains `None`. This repository reconciliation introduces no new token rights, donation commitments, liquidity assurances, or third-party verification claims. Website content, wallet/indexer displays, and external verification decisions require their own evidence; the project URL above records the value in the live JSON.
