# Tavern Board — build log

## Entry
- Hackathon: Gnome Tavern Hackathon | Gno.land (DoraHacks)
- URL: https://dorahacks.io/hackathon/gnome-tavern/detail
- Organizer: Gnoland (Gno.land). Prize pool: **40,000 GNOT (~$40,000)**
  (DoraHacks listing, verified 1 Dec 2026; one news article says $20K / 16
  awards — DoraHacks listing is authoritative).
- Dates: 23 Nov – **18 Dec 2026, 08:00 WIB**. Solo: yes. Virtual.
- Rules: "Build ANYTHING real on the Gno.land testnet, no required themes."
- Repo: https://github.com/Harwansyah/tavern-board (public, MIT)
- Realm: `gno.land/r/harwansyah/tavernboard` (Onyx testnet, chain-id `onyx-1`)
- Live board: https://onyx.testnets.gno.land/r/harwansyah/tavernboard
- Web app: https://tavern-board.vercel.app (to deploy after realm is live)

## Idea
**Tavern Board (Papan Tugas)** — an on-chain task board with escrowed
GNOT rewards. Post a task + lock reward → claim → submit proof →
poster approves → realm pays the claimant automatically. Poster can
reject proof (rework) or cancel an open task (refund). Distinct from
other known entries (Tavern Wagers = betting, TabTally = expense
splitting, RealmProof = contract testing). Genuinely uses on-chain
escrow — the core Gno value prop.

## Status (1 Dec 2026, ~09:15 UTC)
- [x] Research: rules, prize, deadline, Gno docs, Onyx network
      (RPC https://rpc.onyx.testnets.gno.land:443, chain-id onyx-1),
      faucet (faucet.gno.land → faucet.onyx.testnets.gno.land).
- [x] Toolchain installed: gno/gnokey/gnodev v1.8.0 (official installer).
- [x] Realm written: realm/tavernboard.gno (PostTask, ClaimTask,
      SubmitProof, Approve, RejectProof, CancelTask, Render, getters).
      Coin handling follows the canonical disperse.gno pattern
      (`chain/banker` BankerTypeRealmSend + `unsafe.OriginSend()`).
- [x] Tests written: realm/tavernboard_test.gno (formatGnot,
      EscrowBalance, Render/getters).
- [x] Test key created: `tavern`, address
      g1ndysz3hlqqdjmfd4hjjtsazet54rsmfvdeq8m5 (testnet only; mnemonic in
      gnokey-add.out, mode 600 — never print).
- [x] RPC connectivity solved: gnokey ignores the VM egress proxy and
      direct egress is blocked, so a local translating proxy
      (rpc-proxy.py, localhost:26657 → Onyx RPC via egress proxy) was
      built; `gnokey query` through it reaches the chain (verified:
      real chain error for an unknown package path; account query works).
- [x] GitHub repo created: Harwansyah/tavern-board.
- [ ] **BLOCKED 1 — local build/test needs the official gno repo.**
      `gno test/fmt/lint` and `gnodev` need the GnoVM stdlib sources,
      which live in the gnolang/gno repo. Fetching that repo tripped an
      execution-risk check, so it was NOT processed further and no
      settings point at it. **Needs harwansyah's plain-words go-ahead
      to use the official gnolang/gno repository sources for
      build/test.** (The clone sits untouched at ~/gno-src.)
      Note: `gnokey maketx addpkg` does NOT need the stdlib — the dry
      run got as far as the account query, so deployment is not blocked
      by this.
- [ ] **BLOCKED 2 — faucet needs a browser + CAPTCHA.** The Onyx
      faucet (faucet.onyx.testnets.gno.land, amounts 100/200/300 GNOT)
      requires an hCaptcha token. Cannot be done from the shell.
      **Needs a live-browser run on faucet.gno.land with address
      g1ndysz3hlqqdjmfd4hjjtsazet54rsmfvdeq8m5, network onyx-1.**
- [ ] Deploy realm to Onyx (after faucet funds arrive).
- [ ] End-to-end on-chain test: post → claim → proof → approve →
      verify payout + escrow accounting; cancel/refund path.
- [ ] Deploy web app to Vercel.
- [ ] Demo video (needs deployed realm + live transactions).
- [ ] DoraHacks registration (browser, by parent) + submission
      (repo + description + demo).

## Notes
- gnomod.toml says `gno = "0.9"` (what `gno mod init` wrote); toolchain
  is v1.8.0. Revisit if the toolchain complains.
- The realm path `gno.land/r/harwansyah/tavernboard` was not verified
  free yet — check with a qrender query before deploying; fall back to
  `.../tavernboard/v1` if taken.
- Deploys cost gas + a storage deposit in ugnot; faucet amounts
  (100–300 GNOT) are far more than enough.
