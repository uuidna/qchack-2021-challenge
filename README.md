# qchack-2021-challenge · QPU Adapter

The <G|oogl|e> challenge for Quantum Coalition Hackathon 2021

- **Upstream model**: <https://github.com/quantumlib/qchack-2021-challenge>
- **Primary language**: Python
- **QPU endpoint**: <https://qpu.uuidna.com/api/mcp>
- **QPU tools**: `algorithm`, `circuit`, `fault-tolerant-design`
- **QPU register address**: `7272f823-beef-8880-9d3c-9303f57ed980`

## Test

```bash
npm run test:native   # PYTHONPATH=src python3 -m unittest discover -s tests -v
npm test              # node --test tests/adapter.test.ts
```

## Licence

CC-BY-NC-ND-4.0, the licence of the qpu service ([LICENSE](LICENSE)).

## QPU capacity

The QPU register's capacity, read live and multiplied out level by level (122 qubits in one UUID, 32 in a handle, 2^32 handles): see [QPU-CAPACITY.md](QPU-CAPACITY.md) and `node qpu-capacity.mjs`.
