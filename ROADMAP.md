# modpow roadmap

Prepared before the code. v1 boxes are checked only after the tests pass.

## v1
- [x] Huge powers do not fit in memory if you multiply them out. modpow reduces on every step.
- [x] `python modpow.py` prints the worked example
- [x] `python -m unittest test_modpow.py` passes

## Later
- [ ] Montgomery multiplication
- [x] A timing note that this is not a side-channel-safe crypto primitive

## Not in this repository
- No model weights
- No network calls
- No third-party packages

