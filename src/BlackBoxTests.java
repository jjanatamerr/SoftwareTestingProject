import static org.junit.Assert.*;
import org.junit.Test;

public class BlackBoxTests {
    @Test
    public void testDepositValid() {
        Account a = new Account(1000, "Suspended");
        assertTrue(a.deposit(500));
        assertEquals(1500, a.getBalance(), 0.001);
    }
    @Test
    public void testDepositClosedAccount() {
        Account a = new Account(1000, "Closed");
        assertFalse(a.deposit(200));
        assertEquals(1000, a.getBalance(), 0.001);
    }
    @Test
    public void testDepositNegativeAmount() {
        Account a = new Account(500, "Verified");
        assertFalse(a.deposit(-1)); // should fail
        assertEquals(500, a.getBalance(), 0.001);
    }
    @Test
    public void testDepositZeroAmount() {
        Account a = new Account(2000, "Verified");
        assertFalse(a.deposit(0)); // should fail
        assertEquals(2000, a.getBalance(), 0.001);
    }
    @Test
    public void testDepositPositiveAmount() {
        Account a = new Account(1000, "Verified");
        assertTrue(a.deposit(1));
        assertEquals(1001, a.getBalance(), 0.001);
    }
    @Test
    public void testWithdrawValid() {
        Account a = new Account(500, "Verified");
        assertTrue(a.withdraw(200));
        assertEquals(300, a.getBalance(), 0.001);
    }
    @Test
    public void testWithdrawTooMuch() {
        Account a = new Account(100, "Verified");
        assertFalse(a.withdraw(200));
        assertEquals(100, a.getBalance(), 0.001);
    }
    @Test
    public void testWithdrawSuspended() {
        Account a = new Account(500, "Suspended");
        assertFalse(a.withdraw(100));
        assertEquals(500, a.getBalance(), 0.001);

    }
    @Test
    public void testWithdrawClosedAccount() {
        Account a = new Account(500, "Closed");
        assertFalse(a.withdraw(100));
        assertEquals(500, a.getBalance(), 0.001);
    }
    @Test
    public void testWithdrawBoundary() {
        Account a = new Account(500, "Verified");
        assertTrue(a.withdraw(500));
        assertEquals(0, a.getBalance(), 0.001);
    }
    @Test
    public void testWithdrawBoundary2() {
        Account a = new Account(500, "Verified");
        assertTrue(a.withdraw(499));
        assertEquals(1, a.getBalance(), 0.001);
    }
    @Test
    public void testWithdrawBoundary3() {
        Account a = new Account(500, "Verified");
        assertFalse(a.withdraw(501));
        assertEquals(500, a.getBalance(), 0.001);
    }
}
