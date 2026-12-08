package mn.edu.must.sqat;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class GumballMachineTest {

    @Test
    void initialStateWithPositiveGumballsIsIdle() {
        GumballMachine machine = new GumballMachine(3);
        assertEquals(GumballMachine.State.IDLE, machine.getState());
        assertFalse(machine.hasCoin());
        assertEquals(3, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void initialStateWithZeroGumballsIsSoldOut() {
        GumballMachine machine = new GumballMachine(0);
        assertEquals(GumballMachine.State.SOLD_OUT, machine.getState());
        assertFalse(machine.hasCoin());
        assertEquals(0, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void idleInsertCoinTransitionsToReady() {
        GumballMachine machine = new GumballMachine(3);
        boolean result = machine.insertCoin();
        assertTrue(result);
        assertEquals(GumballMachine.State.READY, machine.getState());
        assertTrue(machine.hasCoin());
        assertEquals(3, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void idleEjectCoinStaysIdle() {
        GumballMachine machine = new GumballMachine(3);
        boolean result = machine.ejectCoin();
        assertFalse(result);
        assertEquals(GumballMachine.State.IDLE, machine.getState());
        assertFalse(machine.hasCoin());
        assertEquals(3, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void idleTurnCrankStaysIdle() {
        GumballMachine machine = new GumballMachine(3);
        boolean result = machine.turnCrank();
        assertFalse(result);
        assertEquals(GumballMachine.State.IDLE, machine.getState());
        assertFalse(machine.hasCoin());
        assertEquals(3, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void idleRefillPositiveStaysIdle() {
        GumballMachine machine = new GumballMachine(3);
        boolean result = machine.refill(2);
        assertTrue(result);
        assertEquals(GumballMachine.State.IDLE, machine.getState());
        assertFalse(machine.hasCoin());
        assertEquals(5, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void readyInsertCoinStaysReadyAndRejectsExtraCoin() {
        GumballMachine machine = new GumballMachine(3);
        assertTrue(machine.insertCoin());
        boolean result = machine.insertCoin();
        assertFalse(result);
        assertEquals(GumballMachine.State.READY, machine.getState());
        assertTrue(machine.hasCoin());
        assertEquals(3, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void readyEjectCoinTransitionsToIdle() {
        GumballMachine machine = new GumballMachine(3);
        assertTrue(machine.insertCoin());
        boolean result = machine.ejectCoin();
        assertTrue(result);
        assertEquals(GumballMachine.State.IDLE, machine.getState());
        assertFalse(machine.hasCoin());
        assertEquals(3, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void readyTurnCrankWithMoreThanOneGumballTransitionsToIdle() {
        GumballMachine machine = new GumballMachine(3);
        assertTrue(machine.insertCoin());
        boolean result = machine.turnCrank();
        assertTrue(result);
        assertEquals(GumballMachine.State.IDLE, machine.getState());
        assertFalse(machine.hasCoin());
        assertEquals(2, machine.getGumballs());
        assertEquals(1, machine.getDispensed());
    }

    @Test
    void readyTurnCrankWithLastGumballTransitionsToSoldOut() {
        GumballMachine machine = new GumballMachine(1);
        assertTrue(machine.insertCoin());
        boolean result = machine.turnCrank();
        assertTrue(result);
        assertEquals(GumballMachine.State.SOLD_OUT, machine.getState());
        // I3: SOLD_OUT үед hasCoin == false байх ёстой.
        assertFalse(machine.hasCoin());
        assertEquals(0, machine.getGumballs());
        assertEquals(1, machine.getDispensed());
    }

    @Test
    void readyRefillPositiveStaysReady() {
        GumballMachine machine = new GumballMachine(3);
        assertTrue(machine.insertCoin());
        boolean result = machine.refill(2);
        assertTrue(result);
        assertEquals(GumballMachine.State.READY, machine.getState());
        assertTrue(machine.hasCoin());
        assertEquals(5, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void soldOutInsertCoinStaysSoldOutAndRejectsCoin() {
        GumballMachine machine = new GumballMachine(0);
        boolean result = machine.insertCoin();
        assertFalse(result);
        assertEquals(GumballMachine.State.SOLD_OUT, machine.getState());
        assertFalse(machine.hasCoin());
        assertEquals(0, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void soldOutEjectCoinStaysSoldOut() {
        GumballMachine machine = new GumballMachine(0);
        boolean result = machine.ejectCoin();
        assertFalse(result);
        assertEquals(GumballMachine.State.SOLD_OUT, machine.getState());
        assertFalse(machine.hasCoin());
        assertEquals(0, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void soldOutTurnCrankStaysSoldOut() {
        GumballMachine machine = new GumballMachine(0);
        boolean result = machine.turnCrank();
        assertFalse(result);
        assertEquals(GumballMachine.State.SOLD_OUT, machine.getState());
        assertFalse(machine.hasCoin());
        assertEquals(0, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void soldOutRefillPositiveTransitionsToIdle() {
        GumballMachine machine = new GumballMachine(0);
        boolean result = machine.refill(2);
        assertTrue(result);
        assertEquals(GumballMachine.State.IDLE, machine.getState());
        assertFalse(machine.hasCoin());
        assertEquals(2, machine.getGumballs());
        assertEquals(0, machine.getDispensed());
    }

    @Test
    void regressionLastGumballDispenseClearsCoinFlag() {
        GumballMachine machine = new GumballMachine(1);

        assertTrue(machine.insertCoin());
        assertTrue(machine.turnCrank());

        assertEquals(GumballMachine.State.SOLD_OUT, machine.getState());
        assertFalse(machine.hasCoin());
        assertEquals(0, machine.getGumballs());
        assertEquals(1, machine.getDispensed());
    }
}