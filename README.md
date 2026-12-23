# qchack-2021-challenge · QPU Adapter

The <G|oogl|e> challenge for Quantum Coalition Hackathon 2021

- **Upstream model**: <https://github.com/quantumlib/qchack-2021-challenge>
- **Primary language**: Python
- **Computed by**: the upstream `cirq` package, locally (`grover`, `shor`, `teleportation`, `deutsch_jozsa`, `bernstein_vazirani`, `simon`, `phase_estimation` on `cirq.Simulator`); no network call

## Test

```bash
npm run test:native   # PYTHONPATH=src ${PYTHON:-python3} -m unittest discover -s tests -v (Python ≥ 3.10 with cirq installed)
npm test              # node --test tests/adapter.test.ts
```
