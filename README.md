# 🍺 Tavern Board — Papan Tugas

An on-chain task board with escrowed GNOT rewards, built on **Gno.land**
for the **Gnome Tavern Hackathon** (DoraHacks).

Post a task, lock a GNOT reward in escrow. Claim it, do the work, submit
proof, and get paid automatically when the poster approves. The realm
holds the money — the rules are the code.

- **Realm (Onyx testnet):** `gno.land/r/harwansyah/tavernboard`
- **Live board:** https://onyx.testnets.gno.land/r/harwansyah/tavernboard
- **Web app:** https://tavern-board.vercel.app
- **Hackathon:** https://dorahacks.io/hackathon/gnome-tavern/detail
- **DoraHacks build:** _(link added after submission)_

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
  -pkgpath "gno.land/r/harwansyah/tavernboard" -func PostTask \
  -args "Fix the tavern sign" -args "Repaint the wooden sign by the door" \
  -args 1000000 -send 1000000ugnot \
  -gas-fee 1000000ugnot -gas-wanted 3000000 -broadcast \
  -chainid onyx-1 -remote https://rpc.onyx.testnets.gno.land:443 <yourkey>

# 3. Claim task #0
gnokey maketx call -pkgpath "gno.land/r/harwansyah/tavernboard" \
  -func ClaimTask -args 0 \
  -gas-fee 1000000ugnot -gas-wanted 3000000 -broadcast \
  -chainid onyx-1 -remote https://rpc.onyx.testnets.gno.land:443 <yourkey>

# 4. Submit proof
gnokey maketx call -pkgpath "gno.land/r/harwansyah/tavernboard" \
  -func SubmitProof -args 0 -args "https://example.com/proof" \
  -gas-fee 1000000ugnot -gas-wanted 3000000 -broadcast \
  -chainid onyx-1 -remote https://rpc.onyx.testnets.gno.land:443 <yourkey>

# 5. Approve (poster) — releases the reward to the claimant
gnokey maketx call -pkgpath "gno.land/r/harwansyah/tavernboard" \
  -func Approve -args 0 \
  -gas-fee 1000000ugnot -gas-wanted 3000000 -broadcast \
  -chainid onyx-1 -remote https://rpc.onyx.testnets.gno.land:443 <yourkey>

# Read the board
gnokey query vm/qrender -data 'gno.land/r/harwansyah/tavernboard:' \
  -remote https://rpc.onyx.testnets.gno.land:443
gnokey query vm/qeval -data 'gno.land/r/harwansyah/tavernboard.ListTasks()' \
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
