# Dica Crypto Agentic Skills

Conjunto de regras e ferramentas práticas para agentes de IA locais (Cursor, Cline, Continue, etc.) sob a tese **Dica Crypto** — investimento focardo em Bitcoin, gestão de risco em DeFi e auditoria de contratos.

## Quick Start

```bash
git clone https://github.com/r4rafael/dica-crypto-skills.git
```

Aponte a pasta `dica-crypto-skills` como diretório de regras ou skills do seu agente local:

- **Cursor**: coloque `.cursorrules` na raiz do projeto ou aponte via Settings → Rules.
- **Cline / Continue**: configure o path `./dica-crypto-skills/` como diretório de instruções.

## Scripts Inclusos

### mempool_fees.py
Consulta taxas de transação Bitcoin em tempo real via `mempool.space`.

```bash
python scripts/mempool_fees.py
```

### defi_risk_simulator.py
Simula LTV e preço de liquidação em protocolos de empréstimo (Aave, Compound).

```bash
python scripts/defi_risk_simulator.py --collateral 1.5 --price 60000 --borrow 35000 --threshold 0.8
```

### contract_auditor_etherscan.py
Analisa contratos inteligentes em busca de funções perigosas usando Blockscout.

```bash
python scripts/contract_auditor_etherscan.py --address 0x7Fc66500c84A76Ad7e9c93437bFc5Ac33E2DDaE9
```

## Requisitos

- Python 3.8+
- Nenhuma dependência externa (usa apenas `urllib.request`, `json`, `math`, `argparse`, `re`)

## Licença

MIT