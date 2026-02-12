# Policy Engine

The policy engine is the Zero-Trust decision-making core. It evaluates every action request against declarative policies and returns allow/deny/restrict decisions.

## Architecture

```
Request → PEP (Enforcement Point) → PDP (Decision Point) → Policy Store → Decision
                                                                              ↓
                                                                    Audit Log + Trust Update
```

## Components

### Policies (`policies/`)
- Declarative YAML policy definitions
- Each policy covers one trust boundary or concern
- Policies are versioned and signed

### Enforcement (`enforcement/`)
- `policy_engine.py` — Policy Decision Point (PDP): evaluates policies against request context
- `policy_enforcement.py` — Policy Enforcement Points (PEPs): intercept and gate operations

## Policy Lifecycle
1. Policies defined in YAML by framework architect
2. Loaded at system initialization
3. Evaluated at every PEP on every request
4. Policy violations logged and trigger trust score updates
