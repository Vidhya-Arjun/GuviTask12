from POM.HomePage import HomePage


def test_go_to_url(set_up):
    driver = set_up
    assert driver.current_url == "https://www.guvi.in/","User in incorrect page"

def test_go_to_courses(set_up):
    driver = set_up
    home = HomePage(driver)
    home.locate_course()
    assert True , "Course not found"
def test_go_to_liveclasses(set_up):
    driver = set_up
    home = HomePage(driver)
    home.locate_live_classes()
    assert True , "live classes tag not found"
def test_go_to_Resources(set_up):
    driver = set_up
    home = HomePage(driver)
    home.locate_resources()
    assert True , "Resources not found"
def test_go_to_Products(set_up):
    driver = set_up
    home = HomePage(driver)
    home.locate_products()
    assert True , "Products not found"
def test_go_to_login(set_up):
    driver = set_up
    home = HomePage(driver)
    home.locate_login()
    assert True , "Login not found"
def test_go_to_signup(set_up):
    driver = set_up
    home = HomePage(driver)
    home.locate_sign_in()
    assert True , "Sign UP not found"

