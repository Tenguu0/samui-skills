# `defi position` Response Guide

Full response structure for `baw defi position`. Command syntax, the `--refresh` rule, derived insights, and display rules live in [defi.md](defi.md); open this file when reading a position response in detail.

## Response structure (4-layer hierarchy)

Protocol → Pool → PositionCollection → Position → Token.

```
Response
└── deFiTotalValue  (USD total across all protocols)
└── deFiProtocolVOList[]                       ← Protocol layer
    ├── binanceChainId / protocolId / defiProtocolId / protocolName
    ├── protocolTotalValue
    ├── healthRiskThresholds  (JSON string with health-factor color thresholds for Lending)
    └── poolList[]                              ← Pool layer
        ├── bnPoolId / poolCa / poolType / poolTemplateCode
        ├── poolDetail  (feeTier, spokeName, vaultName, etc — varies by poolType)
        └── positionCollectionList[]            ← PositionCollection layer
            ├── positionCollectionId / positionCollectionTotalValue
            ├── positionCollectionDetail  (healthRate for Lending, collectionDisplayName)
            └── positionList[]                   ← Position layer
                ├── positionId / underlyingAssetName / underlyingAssetId
                ├── assetType  (null / "locked" / "farming")
                ├── investmentIds[]
                ├── positionDetail  (nftId, tickLower, tickUpper, unlockTime, ...)
                └── tokenList                    ← Token layer (grouped by type)
                    ├── supply: TokenVO[]
                    ├── borrow: TokenVO[]
                    └── reward: TokenVO[]
```

## Field reference

| Layer | Key fields | What they mean |
|-------|------------|----------------|
| Protocol | `protocolId` | Chain + version unique (e.g., `bsc_protocol_abc`, `bsc_protocol_xyz`) |
| Protocol | `defiProtocolId` | Cross-chain protocol group (e.g., `protocol_abc`, `protocol_xyz`) |
| Pool | `poolType` | `Lending` / `Liquidity Pool` / `Farming` / `Locked` / `Yield` / etc. |
| Pool | `poolTemplateCode` | Drives client rendering (e.g., `Concentrated_Liquidity_V3`, `Lending_Hub_Spoke`) |
| PositionCollection | `positionCollectionDetail.healthRate` | Lending account health factor (only present for `poolType=Lending`) |
| Position | `assetType` | `null` for normal, `"locked"`, or `"farming"` |
| Position | `tokenList.supply` / `borrow` / `reward` | Tokens grouped by direction |
| Position | `positionDetail.tickLower/tickUpper` | LP V3/V4 price range as raw ticks (no auto-conversion) |
| Position | `positionDetail.unlockTime` | Lock-end timestamp (seconds) for `Staked_Locked` pools |
| Position | `positionDetail.unlockTimeReached` | Boolean; whether `unlockTime` has passed (computed server-side). Use it directly — do not re-compute from current time. |
| Position | `positionDetail.nftId` | NFT-based LP position ID |

## Which layer answers which question

| User question | Where to look |
|---------------|---------------|
| "What's my total DeFi value?" | `deFiTotalValue` |
| "Which protocols do I use?" | `deFiProtocolVOList[].protocolName` + `protocolTotalValue` |
| "What's my lending health factor?" | Find protocol with `poolType=Lending` → `positionCollectionDetail.healthRate`. Health < 1.5 = high risk. |
| "Show me my LP positions" | Filter pools by `poolType="Liquidity Pool"`. `positionDetail.nftId` is the NFT ID. |
| "Are any of my LPs out of range?" | `positionDetail.active`. `false` means current price is outside `tickLower..tickUpper`. |
| "What can I claim?" | `tokenList.reward[]` shows unclaimed rewards / fees |
| "What am I borrowing?" | `tokenList.borrow[]` (only present for `Lending` positions) |
| "Is this protocol supported by Binance Wallet?" | Derived insights in [defi.md](defi.md) → protocol support. |
| "Any redemptions in progress?" | Derived insights in [defi.md](defi.md) → redemption in progress. |
| "Anything I can claim from redemptions?" | Derived insights in [defi.md](defi.md) → claimable redemption. |

## Example (abbreviated)

```json
{
  "success": true,
  "data": {
    "deFiTotalValue": "1807.99",
    "deFiProtocolVOList": [
      {
        "binanceChainId": "56",
        "protocolId": "bsc_protocol_abc",
        "defiProtocolId": "protocol_abc",
        "protocolName": "Protocol ABC",
        "protocolTotalValue": "57.40",
        "healthRiskThresholds": "{...}",
        "poolList": [
          {
            "poolType": "Lending",
            "poolTemplateCode": "Lending_Hub_Spoke",
            "poolDetail": { "spokeName": "Main Market" },
            "positionCollectionList": [
              {
                "positionCollectionDetail": { "healthRate": "1.85" },
                "positionList": [
                  {
                    "underlyingAssetName": "USDT",
                    "tokenList": {
                      "supply": [
                        { "tokenSymbol": "USDT", "tokenAddress": "0x55d3...", "tokenAmount": "100", "tokenValue": "100.00" }
                      ]
                    }
                  }
                ]
              }
            ]
          }
        ]
      }
    ]
  }
}
```
