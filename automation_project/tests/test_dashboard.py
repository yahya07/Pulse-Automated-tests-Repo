import pytest
from pages.dashboard_page import DashboardPage


class TestDashboard:
    def test_dashboard_loads(self, driver):
        dashboard = DashboardPage(driver)
        assert dashboard.is_loaded()
