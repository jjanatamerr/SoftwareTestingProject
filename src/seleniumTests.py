import time
import unittest
from selenium import webdriver                                                                                         
from selenium.webdriver.common.by import By                                                            
from selenium.webdriver.support.ui import Select                                                         
class SimpleBankingTests(unittest.TestCase):
    
    def setUp(self):
        """Setup before each test"""
        self.driver = webdriver.Chrome()
        html_path = "C:/Users/jjana/Desktop/swtp.html"  
        
        if not html_path.startswith("file://"):
            html_path = "file:///" + html_path.replace("\\", "/")
        
        print(f"Loading: {html_path}")
        self.driver.get(html_path)
        time.sleep(2)  
    
    def tearDown(self):
        self.driver.quit()
    
    def change_account_status(self, status):
        buttons = self.driver.find_elements(By.TAG_NAME, "button")
        for btn in buttons:
            if btn.text == status:
                btn.click()
                break
        time.sleep(1)  
    
    def get_account_status(self):
        return self.driver.find_element(By.ID, "accountStatus").text
    
    def get_balance(self):
        balance_text = self.driver.find_element(By.ID, "accountBalance").text
        return float(balance_text.replace('$', ''))
    
    
    def test_1_verified_account_transactions(self):
        """Test 1: Verified accounts should allow all transactions"""
        print("\nTest 1: Testing Verified Account")
        
        self.change_account_status("Verified")
        status = self.get_account_status()
        print(f"Account status: {status}")
        
        deposit_btn = self.driver.find_element(By.ID, "depositBtn")
        withdraw_btn = self.driver.find_element(By.ID, "withdrawBtn")
        transfer_btn = self.driver.find_element(By.ID, "transferBtn")
        
        self.assertTrue(deposit_btn.is_enabled(), "Deposit should be enabled")
        self.assertTrue(withdraw_btn.is_enabled(), "Withdraw should be enabled")
        self.assertTrue(transfer_btn.is_enabled(), "Transfer should be enabled")
        
        print("All transaction buttons enabled for Verified account")
    

    def test_2_closed_account_restrictions(self):
        """Test 2: Closed accounts should block all transactions"""
        print("\nTest 2: Testing Closed Account")
        
        self.change_account_status("Closed")
        status = self.get_account_status()
        print(f"Account status: {status}")
        deposit_btn = self.driver.find_element(By.ID, "depositBtn")
        withdraw_btn = self.driver.find_element(By.ID, "withdrawBtn")
        transfer_btn = self.driver.find_element(By.ID, "transferBtn")
        
        self.assertFalse(deposit_btn.is_enabled(), "Deposit should be disabled")
        self.assertFalse(withdraw_btn.is_enabled(), "Withdraw should be disabled")
        self.assertFalse(transfer_btn.is_enabled(), "Transfer should be disabled")
        
        print("All transaction buttons disabled for Closed account")


    def test_3_suspended_account_restrictions(self):
        """Test 3: Suspended accounts should block all withdraw and transfer"""
        print("\nTest 3: Testing Suspended Account")
        
        self.change_account_status("Suspended")
        status = self.get_account_status()
        print(f"Account status: {status}")
        withdraw_btn = self.driver.find_element(By.ID, "withdrawBtn")
        transfer_btn = self.driver.find_element(By.ID, "transferBtn")
        
        self.assertFalse(withdraw_btn.is_enabled(), "Withdraw should be disabled")
        self.assertFalse(transfer_btn.is_enabled(), "Transfer should be disabled")

        print("Withdraw and transfer buttons disabled for Suspended account")



    def test_4_deposit_functionality(self):
        """Test 4: Deposit should increase balance"""
        print("\nTest 4: Testing Deposit Functionality")
        
        self.change_account_status("Verified")
        
        initial_balance = self.get_balance()
        print(f"Initial balance: ${initial_balance}")
        
        amount = 200
        self.driver.find_element(By.ID, "amount").send_keys(str(amount))
        self.driver.find_element(By.ID, "depositBtn").click()
        time.sleep(1)
        
        new_balance = self.get_balance()
        print(f"New balance: ${new_balance}")
        
        notification = self.driver.find_element(By.ID, "notification")
        self.assertIn("success", notification.text.lower(),
                     "Deposit should show success")
        
        self.assertEqual(new_balance, initial_balance + amount,
                        f"Balance should increase by {amount}")
        
        print(f"Deposit increased balance correctly: ${initial_balance} → ${new_balance}")

        
    
    def test_5_withdrawal_functionality(self):
        """Test 5: Withdrawal should decrease balance"""
        print("\nTest 5: Testing Withdrawal Functionality")
        
        self.change_account_status("Verified")
        
        self.driver.find_element(By.ID, "amount").send_keys("500")
        self.driver.find_element(By.ID, "depositBtn").click()
        time.sleep(1)
        
        balance_before = self.get_balance()
        print(f"Balance before withdrawal: ${balance_before}")
        
        withdraw_amount = 150
        self.driver.find_element(By.ID, "amount").clear()
        self.driver.find_element(By.ID, "amount").send_keys(str(withdraw_amount))
        self.driver.find_element(By.ID, "withdrawBtn").click()
        time.sleep(1)
        
        balance_after = self.get_balance()
        print(f"Balance after withdrawal: ${balance_after}")
        
        notification = self.driver.find_element(By.ID, "notification")
        self.assertIn("success", notification.text.lower(),
                     "Withdrawal should show success")
        
        self.assertEqual(balance_after, balance_before - withdraw_amount,
                        f"Balance should decrease by {withdraw_amount}")
        
        print(f"Withdrawal decreased balance correctly")
    
    def test_6_insufficient_funds(self):
        """Test 6: Withdrawal with insufficient funds should fail"""
        print("\nTest 6: Testing Insufficient Funds")
        
        self.change_account_status("Verified")
        
        current_balance = self.get_balance()
        print(f"Current balance: ${current_balance}")
        
        self.driver.find_element(By.ID, "amount").send_keys(str(current_balance + 1000))
        self.driver.find_element(By.ID, "withdrawBtn").click()
        time.sleep(1)
        
        notification = self.driver.find_element(By.ID, "notification")
        self.assertIn("failed", notification.text.lower(),
                     "Should fail for insufficient funds")
        
        new_balance = self.get_balance()
        self.assertEqual(new_balance, current_balance,
                        "Balance should not change on failed withdrawal")
        
        print("Insufficient funds withdrawal correctly rejected")
     

    def test_7_state_changes(self):
        """Test 7: Verify all status changes work"""
        print("\nTest 7: Testing All Status Changes")
        
        statuses = ["Unverified", "Verified", "Suspended", "Closed"]
        
        for status in statuses:
            self.change_account_status(status)
            current_status = self.get_account_status()
            
            self.assertEqual(current_status, status,
                           f"Failed to change to {status}")
            
            status_element = self.driver.find_element(By.ID, "accountStatus")
            css_class = status_element.get_attribute("class")
            expected_class = f"status-{status.lower()}"
            
            self.assertIn(expected_class, css_class,
                         f"CSS class incorrect for {status}")
            
            print(f"Status '{status}' set correctly with proper styling")

if __name__ == "__main__":
    unittest.main()
    