from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class DashboardPage(BasePage):
    DASHBOARD_HEADER = (By.CLASS_NAME, "dashboard-header")
    
    def is_loaded(self):
        return self.find_element(self.DASHBOARD_HEADER).is_displayed()
