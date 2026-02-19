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
