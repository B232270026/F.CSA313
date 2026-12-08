package mn.edu.must.sqat;

import org.junit.jupiter.api.Test;

import java.util.ArrayList;
import java.util.List;

import static org.junit.jupiter.api.Assertions.assertEquals;

class ExplorerTest {

    private static final String[] EVENTS = {
            "insertCoin", "ejectCoin", "turnCrank", "refill(2)"
    };

    private static final int[] INITIAL_GUMBALLS = {0, 1, 3};
    private static final int MAX_DEPTH = 5;

    @Test
    void checksAllShortEventSequencesAgainstInvariants() {
        int totalSequences = 0;
        int violatingSequences = 0;
        String shortestCounterexample = null;

        // Iterative deepening: depth 0, 1, 2, ... 5.
        // The first counterexample found is therefore a shortest one.
        for (int depth = 0; depth <= MAX_DEPTH; depth++) {
            List<String[]> sequences = generateSequences(depth);

            for (int initialGumballs : INITIAL_GUMBALLS) {
                for (String[] sequence : sequences) {
                    totalSequences++;

                    GumballMachine machine = new GumballMachine(initialGumballs);
                    String violatedInvariant = null;

                    // Check the initial configuration too (depth 0).
                    violatedInvariant = findInvariantViolation(machine);

                    // Check invariants after every event, not only at the end
                    // of the sequence, because an intermediate violation matters.
                    for (String event : sequence) {
                        apply(machine, event);

                        String violation = findInvariantViolation(machine);
                        if (violation != null && violatedInvariant == null) {
                            violatedInvariant = violation;
                        }
                    }

                    if (violatedInvariant != null) {
                        violatingSequences++;

                        if (shortestCounterexample == null) {
                            shortestCounterexample =
                                    "initialGumballs=" + initialGumballs
                                            + ", sequence=" + formatSequence(sequence)
                                            + ", invariant=" + violatedInvariant;
                        }
                    }
                }
            }
        }

        System.out.println("Total sequences checked: " + totalSequences);
        System.out.println("Sequences with invariant violations: " + violatingSequences);
        System.out.println("Shortest counterexample: "
                + (shortestCounterexample == null ? "none" : shortestCounterexample));

        assertEquals(4095, totalSequences,
                "The checker must examine all sequences of lengths 0 through 5 "
                        + "for all three initial configurations.");
        assertEquals(0, violatingSequences,
                "The checker found one or more invariant violations. "
                        + "See the counterexample printed above.");
    }

    private static List<String[]> generateSequences(int depth) {
        List<String[]> sequences = new ArrayList<>();
        generateSequencesRecursive(new String[depth], 0, sequences);
        return sequences;
    }

    private static void generateSequencesRecursive(
            String[] current, int position, List<String[]> sequences) {

        if (position == current.length) {
            sequences.add(current.clone());
            return;
        }

        for (String event : EVENTS) {
            current[position] = event;
            generateSequencesRecursive(current, position + 1, sequences);
        }
    }

    private static void apply(GumballMachine machine, String event) {
        switch (event) {
            case "insertCoin" -> machine.insertCoin();
            case "ejectCoin" -> machine.ejectCoin();
            case "turnCrank" -> machine.turnCrank();
            case "refill(2)" -> machine.refill(2);
            default -> throw new IllegalArgumentException("Unknown event: " + event);
        }
    }

    private static String findInvariantViolation(GumballMachine machine) {
        // I1: gumballs must never be negative.
        if (machine.getGumballs() < 0) {
            return "I1: gumballs >= 0";
        }

        // I2: SOLD_OUT must be equivalent to having zero gumballs.
        boolean soldOut = machine.getState() == GumballMachine.State.SOLD_OUT;
        boolean noGumballs = machine.getGumballs() == 0;
        if (soldOut != noGumballs) {
            return "I2: (state == SOLD_OUT) <=> (gumballs == 0)";
        }

        // I3: a coin is held exactly when the machine is READY.
        boolean ready = machine.getState() == GumballMachine.State.READY;
        if (machine.hasCoin() != ready) {
            return "I3: hasCoin == (state == READY)";
        }

        return null;
    }

    private static String formatSequence(String[] sequence) {
        if (sequence.length == 0) {
            return "[]";
        }
        return "[" + String.join(" -> ", sequence) + "]";
    }
}