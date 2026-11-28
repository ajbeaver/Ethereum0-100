# Lesson 7.2 — Unique ownership and receiver callbacks

**Module:** [07 — Tokens and composition](README.md)

**Prerequisites:** [7.1](lesson01-erc-20-balances-and-allowances.md) for pinned OpenZeppelin setup; Module 06 for callbacks and authorization. No NFT implementation experience is assumed.

## 7.2.1 — A quantity does not identify an object

An ERC-721 ledger maps a token ID to its owner. `ownerOf(id)` answers who owns that ID; `balanceOf(owner)` counts how many IDs the owner holds. A count of three cannot identify which three. The asset identity is network, contract address and token ID: two contracts can both contain token 17 without describing the same object.

A **non-fungible** token represents distinct identity, not necessarily copyright, legal title or the availability of referenced media. Those are additional application/legal/storage claims. Enumeration and metadata are extensions; do not assume the base ownership interface gives a complete list of every token or permanently stores an image.

The [ERC-721 specification](https://eips.ethereum.org/EIPS/eip-721) defines ownership, approval and safe-transfer interfaces. Read the normative transfer/approval requirements separately from optional metadata and enumeration extensions. A local ownership fixture demonstrates selected rules, not complete compliance with every interface requirement.

## 7.2.2 — Authority is attached to ownership context

`approve(spender, id)` grants token-specific transfer authority. `setApprovalForAll(operator, true)` grants broader authority over the owner's tokens in that contract. An approved party can transfer to a different recipient. Neither grant makes the operator the current owner.

Token-specific approval clears when ownership changes. An old owner's operator relationship does not become an operator relationship for the new owner. If Mira transfers token 41 to Jo, a service approved by Mira cannot keep transferring Jo's token merely because an earlier indexer row showed permission. Read authority against current ownership and current ledger state.

For a teaching fixture, store owner-by-ID and token-approved-by-ID mappings, reject unknown IDs rather than silently accepting the zero default, and require caller authority before movement. Clear token-specific approval during transfer, update ownership and both counts consistently, and preserve everything on rejection. These mechanisms are taught so the independent exercise can implement a bounded fixture; it should document omitted operator, callback, metadata or interface-discovery behavior.

## 7.2.3 — A complete worked safe-transfer observation

In the separate token-demo project create `src/DemoCollectible.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;
import {ERC721} from "@openzeppelin/contracts/token/ERC721/ERC721.sol";
import {IERC721Receiver} from "@openzeppelin/contracts/token/ERC721/IERC721Receiver.sol";
contract DemoCollectible is ERC721 {
    constructor(address holder) ERC721("Demo Objects", "DO") {
        _mint(holder, 41);
        _mint(holder, 42);
    }
}
contract AcceptCollectible is IERC721Receiver {
    address public lastOperator;
    uint256 public lastId;
    function onERC721Received(address operator, address, uint256 id, bytes calldata)
        external returns (bytes4)
    {
        lastOperator = operator;
        lastId = id;
        return IERC721Receiver.onERC721Received.selector;
    }
}
contract RejectCollectible is IERC721Receiver {
    function onERC721Received(address, address, uint256, bytes calldata)
        external pure returns (bytes4)
    {
        revert("no collectibles");
    }
}
```

The callback signature supplies operator, prior owner, ID and additional data. `msg.sender` inside the hook is the token contract; the operator argument identifies who initiated the transfer. The required return selector is `0x150b7a02`. Returning an arbitrary selector does not accept the interface. The receiver should validate the calling token and its own supported deposit policy when used as real custody; this permissive demo simply records observations.

Add `test/DemoCollectible.t.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity 0.8.30;
import {Test} from "forge-std/Test.sol";
import {DemoCollectible, AcceptCollectible, RejectCollectible} from "../src/DemoCollectible.sol";
contract DemoCollectibleTest is Test {
    function testSafeDeliveryAndRollback() public {
        address mira = address(0xA11CE);
        DemoCollectible nft = new DemoCollectible(mira);
        AcceptCollectible good = new AcceptCollectible();
        RejectCollectible bad = new RejectCollectible();
        vm.prank(mira);
        nft.safeTransferFrom(mira, address(good), 41);
        assertEq(nft.ownerOf(41), address(good));
        assertEq(good.lastOperator(), mira);
        assertEq(good.lastId(), 41);
        vm.expectRevert(abi.encodeWithSignature("Error(string)", "no collectibles"));
        vm.prank(mira);
        nft.safeTransferFrom(mira, address(bad), 42);
        assertEq(nft.ownerOf(42), mira);
        assertEq(nft.balanceOf(mira), 1);
    }
}
```

Run `forge test --match-contract DemoCollectibleTest -vvvv`. Expect one passing test, a visible accepting callback for 41, and a reverted callback for 42 with ownership restored. Inspect the trace to distinguish the token frame from the receiver. The failed operation does not leave a completed transfer log in the accepted execution.

## 7.2.4 — What “safe” does and does not mean

A safe transfer's receiver check helps avoid transferring an NFT into a contract that cannot accept the defined interface. Ordinary `transferFrom` does not perform that hook. An accepting selector does not prove the recipient will let the owner withdraw later, that it recognizes your deposit, or that its code is benign.

A hook is an external callback before the original safe transfer returns. If an application transfers an NFT before consuming its own claim, the receiver can call back while the claim is stale. Apply the same consistency analysis as native ETH: effects and shared invariants must hold at the interaction boundary; propagated rejection restores the transaction's effects. A reentrancy guard on an unrelated function does not solve every custody path.

For an NFT escrow, obligations are records keyed by asset identity and claimant, not a sum of fungible wei. An aggregate count can pass while custody of the wrong ID changes. Test owner, ID, approval clearing, recipient and caller separately. Lab Escrow remains native ETH; an NFT extension would need a different custody interface and threat model.

## 7.2.5 — Troubleshooting and ecosystem consequences

If a transfer reverts before the hook, inspect ownership and caller approval. If no callback appears, you may have used `transferFrom`, sent to an EOA, or exercised a different implementation. If the receiver returns the wrong selector, ensure its function signature and `bytes4` return match the standard. If an old approval appears usable, check whether the test actually changed the owner before making the second call.

Wallets, marketplaces and custody services depend on these interfaces but add their own signatures, order execution and upgrade authority. Reading the base standard identifies the minimum token behavior, not all marketplace guarantees. OpenZeppelin's [ERC-721 API](https://docs.openzeppelin.com/contracts/5.x/api/token/erc721) explains its chosen implementation; pin its source version for reproduced tests instead of treating every deployed NFT as that library.

## Knowledge checks

Why is balanceOf insufficient to identify the held assets? Which approvals clear or stop applying when ownership changes? Why can a correct acceptance selector coexist with a dangerous callback? What exactly does the failed-transfer test establish? Complete the [exercise](exercises/lesson02/lesson02.md), then [dependencies](lesson03-external-dependencies.md).
