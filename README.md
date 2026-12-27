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

## Donate or partner

Donations, and partnerships that apply for grants together with us, go through psg.bg: [psg.bg/grants](https://psg.bg/grants) holds the partnership application. The author can also be supported directly through the links in [.github/FUNDING.yml](.github/FUNDING.yml).
