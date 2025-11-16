from login import login

email = "al064601@uacam.mx"
password = "PaSsW0rd!"

def test_pass_null():
    assert login(email, None) == False

def test_pass_min_length():
    assert login(email, "123!Mm") == False

def test_pass_upper_lower():
    assert login(email, "PASSWORD!") == False
    assert login(email, "password!") == False

def test_pass_number():
    assert login(email, "!Mmpassw") == False

def test_pass_special_char():
    assert login(email, "PaSsW0Rd") == False

def test_pass_contains_user():
    assert login(email, "al064601P!") == False

def test_email_null():
    assert login(None, password) == False

def test_email_min_length():
    assert login("o@gmail.com", password) == False

def test_email_has_domain():
    assert login("al064601@", password) == False

def test_email_has_at():
    assert login("alexgmail.com", password) == False

