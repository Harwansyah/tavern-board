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

## Status (1 Dec 2026, ~09:45 UTC) — DEPLOYED + E2E PASSED
- [x] **Key recovered:** `tavern` re-imported from the saved mnemonic in
      gnokey-add.out with a NEW passphrase (go-ahead given 1 Dec ~16:31
      WIB). Same address g1ndysz3hlqqdjmfd4hjjtsazet54rsmfvdeq8m5
      (same pubkey). Passphrase in `tavern-passphrase` (mode 600,
      gitignored). Mnemonic/passphrase never printed anywhere.
- [x] **Faucet DONE + VERIFIED:** 100 GNOT (100000000 ugnot) on the
      tavern address, account 3877, seq 0 (1 Dec ~16:23 WIB).
- [x] **Realm DEPLOYED (1 Dec ~16:37 WIB):**
      `gno.land/r/g1ndysz3hlqqdjmfd4hjjtsazet54rsmfvdeq8m5/tavernboard`
      (realm address g1fjt382lf4q000fs9gaxszceh4kry2ym259fj3c).
      Deploy cost: 21,000,000 ugnot gas fee (overpaid — gas used
      ~17.2M at 1 ugnot/1000 gas) + 1,547,200 ugnot storage deposit.
      Deploy tx hash: NOT recoverable from the public RPC — four
      attempts (block scans of heights 1545685–1545782, `blockchain`
      metas, `tx_search`) all failed: reachable blocks in the deploy
      window (1545685–1545715) are all 0-tx, the tx sits in a block
      the public RPC will not serve, and `tx_search` is not exposed.
      Deployment itself is proven (realm renders live via qrender,
      deployer seq advanced 0→1). The broadcast printed "Tx already
      exists in cache" because the proxy retried the broadcast POST;
      the first copy committed — see note below.
- [x] **Namespace: `r/harwansyah` NOT obtainable on Onyx.** The deploy
      dry run failed with "not authorized to deploy packages to
      namespace `harwansyah`"; `r/sys/names.IsAuthorizedAddressForNamespace`
      returns false for "harwansyah" and true for the deployer's own
      address. The name registry (`r/sys/namereg/v0`) only accepts names
      matching `nym-[a-z]{5,13}\d{3}` (`ValidateNymFormat("harwansyah")`
      errors), and the user-facing `r/gnoland/users/v1` realm does not
      exist on Onyx. Deployed under the personal-address namespace
      instead. All repo/docs references updated to the PA path.
- [x] **End-to-end test PASSED (1 Dec ~16:40 WIB):** post → claim →
      proof → approve → payout verified; cancel/refund verified.
      Task #0 `[done]` (1 GNOT paid out), task #1 `[cancelled]`
      (0.5 GNOT refunded), `EscrowBalance()` = 0, `TaskCount()` = 2,
      deployer balance reconciles exactly. Tx hashes (base64):
      Post#0 `LFuP0892M9WDa4o51Ado124s9moBHURzFq+D6qb1G3Q=`,
      Claim `39U3stIq3H7j1SNyVRHGWXXMsDVzh4gQYIruzQvZS4g=`,
      Proof `oPO/FeLqAMNSdrPYBKnfuk/5NNthpSkgNIaFDWNkXRM=`,
      Approve `d5nrAzULMLUGqQWYvRn1rOIByZkspwkiP1J0e+k6FkQ=`,
      Post#1 `csYW8y6CetjSO2mGowHkrDRXe7jysXjMVfKVILidmJw=`,
      Cancel#1 `MtkuavGetZAoPuZz924PjN8LMo4QqJ7NOuCQzXjVog4=`
      (hex `32D92E6AF19EB590283EE673F76E0F8CDF0B328E10A89ECD3AE090CD78D5A20E`,
      height 1545763 — recovered from a block scan; the gnokey
      output showed the proxy-retry "already exists in cache" display
      instead of the hash). Hex forms of the other five:
      Post#0 `2C5B8FD3CF7633D5836B8A39D40768D76E2CF66A011D447316AF83EAA6F51B74`
      (height 1545749), Claim `DFD537B2D22ADC7EE3D523725511C65975CCB03573878810608AEECD0BD94B88`,
      Proof `A0F3BF15E2EA00C35276B3D804A9DFBA4FF934DB61A529203486850D63645D13`
      (height 1545753), Approve `7799EB03350B30B506A90598BD19F5ACE201C9992CA709223F52747BE93A1644`,
      Post#1 `72C616F32E827AD8D23B6986A301E4AC34577BB8F2B178CC55F29520B89D989C`.
      Deployer balance after e2e: 77,168,200 ugnot, seq 7.
- [x] **RPC proxy hardened (v2):** retries transient upstream failures
      and always answers instead of dropping the connection; broadcast
      methods are sent exactly once (no retry) to avoid duplicate
      "Tx already exists in cache" reports. Proxy runs as a tracked
      background session (127.0.0.1:26657).
- [ ] **BLOCKED 1 (unchanged) — local build/test needs the official
      gno repo.** `gno test/fmt/lint` and `gnodev` need the GnoVM
      stdlib sources (gnolang/gno repo). Still no go-ahead for that
      (separate from the deploy/recovery go-aheads).
- [ ] Deploy web app to Vercel.
- [ ] Demo video (needs deployed realm + live transactions — now
      available; shot list in demo-video-script.md).
- [ ] DoraHacks registration (browser, by parent) + submission
      (repo + description + demo).

## Old status (1 Dec 2026, ~09:15 UTC)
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
