import static org.junit.Assert.*;
import org.junit.Test;

public class StateBasedTests {

    @Test
    public void verifiedAccountAllowsDeposit() {
        Account a = new Account(500, "Verified");
        assertTrue(a.deposit(100));
        assertEquals(600,a.getBalance(),0.001);
    }
    @Test
    public void verifiedAccountAllowsWithdraw() {
        Account a = new Account(500, "Verified");
        assertTrue(a.withdraw(100));
        assertEquals(400,a.getBalance(),0.001);

    }




    @Test
    public void suspendedAccountAllowsDeposit() {
        Account a = new Account(500, "Suspended");
        assertTrue(a.deposit(100));
        assertEquals(600,a.getBalance(),0.001);
    }

    @Test
    public void suspendedAccountBlocksWithdraw() {
        Account a = new Account(500, "Suspended");
        assertFalse(a.withdraw(100));
        assertEquals(500,a.getBalance(),0.001);

    }




    @Test
    public void closedAccountBlocksDeposit() {
        Account a = new Account(500, "Closed");
        assertFalse(a.deposit(100));
        assertEquals(500,a.getBalance(),0.001);

    }
    @Test
    public void closedAccountBlocksWithdraw() {
        Account a = new Account(500, "Closed");
        assertFalse(a.withdraw(100));
        assertEquals(500,a.getBalance(),0.001);

    }
}
