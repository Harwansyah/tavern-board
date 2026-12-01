# 🍺 Tavern Board — Papan Tugas

An on-chain task board with escrowed GNOT rewards, built on **Gno.land**
for the **Gnome Tavern Hackathon** (DoraHacks).

Post a task, lock a GNOT reward in escrow. Claim it, do the work, submit
proof, and get paid automatically when the poster approves. The realm
holds the money — the rules are the code.

- **Realm (Onyx testnet):** `gno.land/r/g1ndysz3hlqqdjmfd4hjjtsazet54rsmfvdeq8m5/tavernboard`
- **Realm address:** `g1fjt382lf4q000fs9gaxszceh4kry2ym259fj3c`
- **Live board:** https://onyx.testnets.gno.land/r/g1ndysz3hlqqdjmfd4hjjtsazet54rsmfvdeq8m5/tavernboard
- **Web app:** https://tavern-board.vercel.app _(to deploy)_
- **Hackathon:** https://dorahacks.io/hackathon/gnome-tavern/detail
- **DoraHacks build:** _(link added after submission)_

## Deployed — live on Onyx (1 Dec 2026)

Deployed 1 Dec 2026 from the `tavern` test key
(`g1ndysz3hlqqdjmfd4hjjtsazet54rsmfvdeq8m5`). Deploy cost: 21,000,000
ugnot gas fee (overpaid — the gas used was ~17.2M at 1 ugnot/1000 gas, so
~17,195 ugnot would have sufficed) + 1,547,200 ugnot storage deposit.

> **Namespace note:** the realm was planned as
> `gno.land/r/harwansyah/tavernboard`, but that namespace is not
> obtainable on Onyx: the on-chain name registry (`r/sys/namereg/v0`)
> only accepts names matching `nym-[a-z]{5,13}\d{3}`, and
> `IsAuthorizedAddressForNamespace(addr, "harwansyah")` returns false.
> The realm is therefore deployed under the personal-address namespace
> `gno.land/r/<deployer-address>/tavernboard`, which the chain authorizes
> for anyone deploying under their own address (verified on-chain:
> `IsAuthorizedAddressForNamespace(addr, addr)` = true).

End-to-end test on-chain (1 Dec 2026, all from the `tavern` key, Onyx):

| Step | Tx hash (base64, as printed by gnokey) | Result |
| ---- | -------------------------------------- | ------ |
| PostTask #0 (1 GNOT reward) | `LFuP0892M9WDa4o51Ado124s9moBHURzFq+D6qb1G3Q=` | 1,000,000 ugnot escrowed in realm |
| ClaimTask 0 | `39U3stIq3H7j1SNyVRHGWXXMsDVzh4gQYIruzQvZS4g=` | claimed |
| SubmitProof 0 | `oPO/FeLqAMNSdrPYBKnfuk/5NNthpSkgNIaFDWNkXRM=` | proof recorded |
| Approve 0 | `d5nrAzULMLUGqQWYvRn1rOIByZkspwkiP1J0e+k6FkQ=` | 1,000,000 ugnot paid to claimant |
| PostTask #1 (0.5 GNOT reward) | `csYW8y6CetjSO2mGowHkrDRXe7jysXjMVfKVILidmJw=` | 500,000 ugnot escrowed |
| CancelTask 1 | `MtkuavGetZAoPuZz924PjN8LMo4QqJ7NOuCQzXjVog4=` | 500,000 ugnot refunded |

Hex forms (SHA-256 of the raw tx) and block heights, recovered from a
block scan 1 Dec 2026: PostTask #0 `2C5B8FD3CF7633D5836B8A39D40768D76E2CF66A011D447316AF83EAA6F51B74`
(height 1545749), ClaimTask `DFD537B2D22ADC7EE3D523725511C65975CCB03573878810608AEECD0BD94B88`,
SubmitProof `A0F3BF15E2EA00C35276B3D804A9DFBA4FF934DB61A529203486850D63645D13`
(height 1545753), Approve `7799EB03350B30B506A90598BD19F5ACE201C9992CA709223F52747BE93A1644`,
PostTask #1 `72C616F32E827AD8D23B6986A301E4AC34577BB8F2B178CC55F29520B89D989C`,
CancelTask `32D92E6AF19EB590283EE673F76E0F8CDF0B328E10A89ECD3AE090CD78D5A20E`
(height 1545763).

Verified after the run: task #0 `[done]` with proof, task #1
`[cancelled]`, `EscrowBalance()` = 0, `TaskCount()` = 2, deployer balance
reconciles exactly (escrow in = escrow out, only gas + storage fees spent).

## How it works

| Step | Who | What happens on-chain |
| ---- | --- | --------------------- |
| 1. Post | anyone | `PostTask` locks your GNOT reward in the realm as escrow |
| 2. Claim | anyone | `ClaimTask` reserves an open task for you |
| 3. Prove | claimant | `SubmitProof` attaches proof (text or link) |
| 4. Approve | poster | `Approve` releases the escrowed reward to the claimant |
| — Reject | poster | `RejectProof` sends the task back for rework |
| — Cancel | poster | `CancelTask` refunds the reward (open tasks only) |

Only the poster can approve, reject or cancel their own task. Only the
claimant can submit proof. Every state-changing call is a real
transaction on the Onyx testnet — no off-chain database anywhere.

## Use it (Onyx testnet, chain-id `onyx-1`)

```sh
# 1. Get test GNOT from the faucet: https://faucet.gno.land (pick onyx-1)
# 2. Post a task with a 1 GNOT reward (1000000 ugnot)
gnokey maketx call \
  -pkgpath "gno.land/r/g1ndysz3hlqqdjmfd4hjjtsazet54rsmfvdeq8m5/tavernboard" -func PostTask \
  -args "Fix the tavern sign" -args "Repaint the wooden sign by the door" \
  -args 1000000 -send 1000000ugnot \
  -gas-fee 10000ugnot -gas-wanted 3000000 -broadcast \
  -chainid onyx-1 -remote https://rpc.onyx.testnets.gno.land:443 <yourkey>

# 3. Claim task #0
gnokey maketx call -pkgpath "gno.land/r/g1ndysz3hlqqdjmfd4hjjtsazet54rsmfvdeq8m5/tavernboard" \
  -func ClaimTask -args 0 \
  -gas-fee 10000ugnot -gas-wanted 3000000 -broadcast \
  -chainid onyx-1 -remote https://rpc.onyx.testnets.gno.land:443 <yourkey>

# 4. Submit proof
gnokey maketx call -pkgpath "gno.land/r/g1ndysz3hlqqdjmfd4hjjtsazet54rsmfvdeq8m5/tavernboard" \
  -func SubmitProof -args 0 -args "https://example.com/proof" \
  -gas-fee 10000ugnot -gas-wanted 3000000 -broadcast \
  -chainid onyx-1 -remote https://rpc.onyx.testnets.gno.land:443 <yourkey>

# 5. Approve (poster) — releases the reward to the claimant
gnokey maketx call -pkgpath "gno.land/r/g1ndysz3hlqqdjmfd4hjjtsazet54rsmfvdeq8m5/tavernboard" \
  -func Approve -args 0 \
  -gas-fee 10000ugnot -gas-wanted 3000000 -broadcast \
  -chainid onyx-1 -remote https://rpc.onyx.testnets.gno.land:443 <yourkey>

# Read the board
gnokey query vm/qrender -data 'gno.land/r/g1ndysz3hlqqdjmfd4hjjtsazet54rsmfvdeq8m5/tavernboard:' \
  -remote https://rpc.onyx.testnets.gno.land:443
gnokey query vm/qeval -data 'gno.land/r/g1ndysz3hlqqdjmfd4hjjtsazet54rsmfvdeq8m5/tavernboard.ListTasks()' \
  -remote https://rpc.onyx.testnets.gno.land:443
```

Minimum reward: 100000 ugnot (0.1 GNOT). 1 GNOT = 1,000,000 ugnot.

## Repo layout

```
realm/            Gno realm source (tavernboard.gno + tests)
web/              static web app (board viewer + gnokey command helper)
BUILD.md          build log, status and blockers
demo-video-script.md   shot list for the demo video
```

## Stack

- **Gno v1.8** (`gno`, `gnokey`, `gnodev`) — smart contracts in Gno, a
  deterministic variant of Go. Realm + `chain/banker` escrow, no
  dependencies beyond the Gno standard library.
- **Onyx testnet** (`onyx-1`) — the current Gno.land testnet.
- **Web app:** vanilla HTML/CSS/JS, no build step, hosted on Vercel.

## Hackathon

Gnome Tavern Hackathon | Gno.land — 23 Nov – 18 Dec 2026. Build anything
real on the Gno.land testnet, no required themes. Prize pool 40,000 GNOT.
Solo entry by Harwansyah (DoraHacks: manteljr2).

## License

MIT
