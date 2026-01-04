import static org.junit.Assert.*;
import org.junit.Test;

public class CreditScoreTests {

    CreditScoreService service = new CreditScoreService();

    @Test
    public void testCreditScoreBelowMinimumRange() {
        assertFalse(service.isCreditScoreValid(250));
    }
    @Test
    public void testCreditScoreAboveMaximumRange() {
        assertFalse(service.isCreditScoreValid(900));
    }
    @Test
    public void testCreditScoreAtMinimumBoundary() {
        assertFalse(service.isCreditScoreValid(300));
    }
    @Test
    public void testCreditScoreJustBelowApprovalBoundary() {
        assertFalse(service.isCreditScoreValid(599));
    }
    @Test
    public void testCreditScoreAtApprovalBoundary() {
        assertTrue(service.isCreditScoreValid(600));
    }
    @Test
    public void testCreditScoreAtMaximumBoundary() {
        assertTrue(service.isCreditScoreValid(850));
    }

}



