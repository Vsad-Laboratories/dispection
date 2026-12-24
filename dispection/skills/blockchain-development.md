# Blockchain Development

## Overview
Blockchain development builds decentralized applications (dApps) and systems that leverage distributed ledger technology for transparency, immutability, and trustless consensus. It combines cryptography, peer‑to‑peer networking, smart‑contract logic, and incentive modeling.

## Core Concepts
- **Blockchain Architecture**: Blocks, chains, timestamps, difficulty target, nonce, Merkle trees, consensus mechanisms (Proof‑of‑Work, Proof‑of‑Stake, Delegated PoS, Byzantine Fault Tolerance).
- **Cryptography**: Public‑private key pairs (ECDSA secp256k1, ed25519), hash functions (SHA‑256, Keccak‑256), digital signatures, zero‑knowledge proofs, hash‑linked lists.
- **Smart Contracts**: Self‑executing code deployed on‑chain; Solidity (EVM), Rust (Substrate/Cumulus), Michelson (Tezos), Move (Aptos/MovePro). Capabilities: state variables, functions, events, modifiers, inheritance, libraries.
- **Transactions**: Structure (from, to, value, data, gas limit, gas price), signing (ECDSA), broadcast, mempool, confirmation, receipt (status, logs, gasUsed).
- **Token Standards**: ERC‑20 (fungible), ERC‑721 (non‑fungible/ NFT), ERC‑1155 (semi‑fungible), BEP‑20 (Binance Smart Chain), SPL (Solana).
- **Decentralized Storage**: IPFS, Filecoin, Swarm, Arweave; content‑addressed storage, pinning, gateway services.
- **Oracles**: Bridge between on‑chain and off‑chain data; Chainlink, Bandereum, Witnet, DIA; risk of centralization.

## Essential Tools & Technologies
- **Smart‑Contract Languages**: Solidity, Vyper, Rust (Substrate), Move, Clarity (Stacks).
- **Development Frameworks**: Hardhat, Foundry (Foundry‑rs), Truffle, Embark, Scaffold‑ETH, OpenZeppelin Contracts, Buidler.
- **Local Blockchains**: Hardhat Node, Ganache, Anvil (Foundry), Docker‑based testnets (geth, parity, besu).
- **Testing**: Chai, Mocha, Hardhat EVM cheatcodes, Foundry fuzz tests, property‑based testing (Foundry‑fuzz), integration tests with live nodes.
- **Deployment & Verification**: Etherscan verification, Verify on Polygon/Mumbai, Hardhat verify, Foundry upcast, IPFS deployment.
- **Frontend Integration**: ethers.js, web3.js, wagmi, lit‑core, react‑hooks, walletconnect, MetaMask provider.
- **Tooling**: Truffle Suite, OpenZeppelin Defender (automated monitoring), Tenderly (simulation & debugging), Block native.

## Best Practices
- **Secure Smart Contracts**: Use established libraries (OpenZeppelin); avoid re‑entrancy, integer overflow/underflow, unchecked external calls, access control issues.
- **Test Extensively**: Unit tests for each function, fuzz testing (Foundry fuzz, Harvey), property‑based tests, test coverage on boundary conditions.
- **Version Control**: Keep contracts and scripts in Git; use semantic versioning; tag releases.
- **Gas Optimization**: Minimize state writes, use `struct` packing, avoid loops over storage, use `calldata` vs `memory`, compile with optimizer enabled.
- **Upgradeability Patterns**: Proxy pattern (EREC‑1967, Transparent Proxy), use `initcode`, keep implementation minimal, test upgrades on testnet.
- **Access Control**: Use `onlyOwner`, `role‑based` access (OpenZeppelin AccessControl), multisig wallets (Gnosis Safe) for critical functions.

## Common Patterns & Architectures
- **Proxy + Implementation**: Separate logic and state; enable contract upgrades without changing address.
- **Factory Pattern**: Deploy multiple instances of the same contract with distinct parameters.
- **Adapter Pattern**: Wrap external APIs or legacy contracts to match expected interface.
- **Timelock Controller**: Delay before execute; governance safety mechanism.
- **Multisig Governance**: Quorum‑based proposal/approval for parameter changes or emergency pauses.

## Learning Resources
- **Solidity Documentation**: Language reference, compiler options, tooling.
- **Crypto Zombies**: Interactive Solidity learning game.
- **Ethereum.org Developer Portal**: Guides, tutorials, patterns.
- **Foundry Book**: Comprehensive Foundry documentation, fuzzing, cheatcodes.
- **Bitcoin Whitepaper & Ethereum Yellow Paper**: Foundational consensus and EVM spec.

## Agent Workflow Guidelines
1. **Define use case**: Currency, NFT, governance, supply‑chain, gaming, DeFi, identity.
2. **Choose blockchain platform**: Ethereum, BNB Chain, Solana, Polkadot, Avalanche, Hyperledger Fabric (permissioned), or build a private chain.
3. **Set up development environment**: Install Node.js, Foundry/Hardhat, wallet (MetaMask), testnet faucet.
4. **Write and test smart contracts**: Implement core logic; run unit/fuzz tests on local testnet; achieve adequate coverage.
5. **Integrate frontend**: Connect wallet, read state via ethers.js, send transactions, handle errors and confirmations.
6. **Deploy to testnet**: Verify contract source, verify on block explorer, run integration tests.
7. **Audit & harden**: Run static analysis, manual code review, consider formal verification for high‑value contracts.
8. **Maintain**: Monitor gas usage, update dependencies, apply security patches, respond to emergent vulnerabilities.

## Do's and Don'ts
- ✅ Do use OpenZeppelin contracts for standard patterns (ERC‑20, ERC‑721, AccessControl).
- ✅ Do test contract interactions with multiple accounts and edge cases before mainnet.
- ❌ Don't store sensitive user data on‑chain; on‑chain data is permanent and public.
- ❌ Don't write custom cryptography; rely on vetted libraries and standards.