
public class CreditScoreService {

    public boolean isCreditScoreValid(int creditScore) {

        // Invalid range check
        if (creditScore < 300 || creditScore > 850) {
            return false;
        }

        // Approval threshold
        if (creditScore < 600) {
            return false;
        }

        return true;
    }
}





