import static org.junit.Assert.*;
import org.junit.Test;

public class WhiteBoxTests {
    @Test
    public void depositNegativeAmount() {
        Account a = new Account(500, "Verified");
        assertFalse(a.deposit(-10));
        assertEquals(500, a.getBalance(), 0.001);
    }

    @Test
    public void depositClosedAccount() {
        Account a = new Account(500, "Closed");
        assertFalse(a.deposit(100));
        assertEquals(500, a.getBalance(), 0.001);
    }

    @Test
    public void depositValidCase() {
        Account a = new Account(500, "Verified");
        assertTrue(a.deposit(200));
        assertEquals(700, a.getBalance(), 0.001);
    }



    @Test
    public void withdrawClosedAccount() {
        Account a = new Account(500, "Closed");
        assertFalse(a.withdraw(100));
        assertEquals(500, a.getBalance(), 0.001);
    }
    @Test
    public void withdrawSuspendedAccount() {
        Account a = new Account(500, "Suspended");
        assertFalse(a.withdraw(100));
        assertEquals(500, a.getBalance(), 0.001);
    }
    @Test
    public void withdrawOverdraft() {
        Account a = new Account(100, "Verified");
        assertFalse(a.withdraw(200));
        assertEquals(100, a.getBalance(), 0.001);
    }
    @Test
    public void withdrawValid() {
        Account a = new Account(500, "Verified");
        assertTrue(a.withdraw(100));
        assertEquals(400, a.getBalance(), 0.001);
    }


}
