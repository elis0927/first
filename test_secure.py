def test_secure_page(logged_in_session):
    page = logged_in_session.get("https://the-internet.herokuapp.com/secure",
timeout=15)
    assert page.status_code == 200
    assert "tomsmith" in page.text

def test_secure_area_title(logged_in_session):
    page = logged_in_session.get("https://the-internet.herokuapp.com/secure",
timeout=15)
    assert page.url.endswith("/secure")
    assert "Secure Area" in page.text