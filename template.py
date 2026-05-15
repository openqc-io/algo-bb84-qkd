"""Auto-generated template for bb84-qkd.

Migrated to four-axis model. QASM inlined so the sandbox (no file/network
access) can execute it without reading circuit.qasm at runtime.
"""


_QASM = "OPENQASM 2.0;\ninclude \"qelib1.inc\";\n// BB84 QKD: one-round demonstration\n// bits=1,0,1,0; Alice bases=Z,X,X,Z; Bob measures in Z,Z,X,Z\nqreg q[4];\ncreg c[4];\n// Alice's encoding\n// q[0]: bit=1, basis=Z -> |1>\nx q[0];\n// q[1]: bit=0, basis=X -> |+>\nh q[1];\n// q[2]: bit=1, basis=X -> |->\nx q[2]; h q[2];\n// q[3]: bit=0, basis=Z -> |0>  (already |0>)\n// Bob's measurements\n// q[0]: measure in Z (no gate needed)\n// q[1]: measure in Z (basis mismatch -> random result)\n// q[2]: measure in X (apply H before measuring)\nh q[2];\n// q[3]: measure in Z (no gate needed)\nmeasure q[0] -> c[0];\nmeasure q[1] -> c[1];\nmeasure q[2] -> c[2];\nmeasure q[3] -> c[3];\n"


class AlgorithmTemplate:

    def build(self, input_data, ctx):
        return {
            "type": "circuit",
            "qasm_code": _QASM,
        }

    def interpret(self, raw_result, input_data):
        counts = raw_result.get("counts", {})
        total = sum(counts.values()) or 1
        probabilities = {state: c / total for state, c in counts.items()}
        return {
            "counts": counts,
            "probabilities": probabilities,
            "total_shots": total,
        }
