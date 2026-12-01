# Demo video — shot list (record after the realm is deployed)

Target: 60–90 seconds, screen recording + short captions. Uploaded by
harwansyah from his phone as Unlisted (same as Tagihan Kilat).

## Shots
1. (5s) Web app open (tavern-board.vercel.app) — hero + "Cara main".
2. (10s) Live board iframe — the realm page on Onyx testnet, tasks listed.
3. (15s) Terminal: `gnokey maketx call ... PostTask` with a 1 GNOT reward
   — show the tx hash / success output.
4. (5s) Refresh the board — new task appears as "open".
5. (10s) Terminal: `ClaimTask` then `SubmitProof` from a second key.
6. (5s) Refresh the board — task shows "submitted" with the proof link.
7. (10s) Terminal: `Approve` from the poster key.
8. (10s) Refresh the board — task shows "done"; show the claimant's
   balance increase via `gnokey query bank/balances/<addr>`.
9. (5s) End card: repo + realm + DoraHacks links.

## Notes
- Use the `tavern` test key for the poster and a second test key for the
  claimant (create with `gnokey add tavern-claimant`).
- Keep all amounts in testnet ugnot; nothing here has real value.
- Narration (optional, Indonesian): one line per shot, recorded over the
  screen capture.
