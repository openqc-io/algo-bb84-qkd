# BB84 Quantum Key Distribution

> **Category**: cryptography &nbsp;|&nbsp; **Difficulty**: intermediate &nbsp;|&nbsp; **Qubits**: 4 &nbsp;|&nbsp; **Gates**: 7 &nbsp;|&nbsp; **Depth**: 4

BB84, the first quantum key distribution protocol, uses the non-orthogonality of quantum states to detect eavesdropping. Alice encodes random bits using either the Z basis (|0⟩/|1⟩) or X basis (|+⟩/|−⟩). Bob measures in a random basis. Where bases match, the bit is kept; mismatches are discarded. Any eavesdropping introduces detectable errors. This circuit models one round of BB84 with fixed bits=1010 and Alice bases=Z,X,X,Z; Bob measures in Z,Z,X,Z.

## Expected Output

c[0]=1 (match), c[1]=? (mismatch—random), c[2]=1 (match), c[3]=0 (match)

## Circuit

The OpenQASM 2.0 circuit is in [`circuit.qasm`](./circuit.qasm).

```
OPENQASM 2.0;
include "qelib1.inc";
// BB84 QKD: one-round demonstration
// bits=1,0,1,0; Alice bases=Z,X,X,Z; Bob measures in Z,Z,X,Z
qreg q[4];
creg c[4];
// Alice's encoding
// q[0]: bit=1, basis=Z -> |1>
x q[0];
// q[1]: bit=0, basis=X -> |+>
h q[1];
// q[2]: bit=1, basis=X -> |->
x q[2]; h q[2];
// q[3]: bit=0, basis=Z -> |0>  (already |0>)
// Bob's measurements
// q[0]: measure in Z (no gate needed)
// q[1]: measure in Z (basis mismatch -> random result)
// q[2]: measure in X (apply H before measuring)
h q[2];
// q[3]: measure in Z (no gate needed)
measure q[0] -> c[0];
measure q[1] -> c[1];
measure q[2] -> c[2];
measure q[3] -> c[3];
```

## Tags

`qkd` `bb84` `cryptography` `key-distribution` `security`

## References

- [Bennett & Brassard (1984). Quantum Cryptography: Public Key Distribution and Coin Tossing. ICCSSP '84](https://doi.org/10.1016/j.tcs.2014.05.025)

## License

MIT — part of the [OpenQC Algorithm Catalog](https://github.com/openqc-algorithms).
