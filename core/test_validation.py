from validation import validate_criterion

def test_lower():
    assert validate_criterion(5,{"direction": "lower", "value": 10})== "meets"

def test_higher():
    assert validate_criterion(15,{"direction": "higher", "value": 10})== "meets"

def test_boolean():
    assert validate_criterion(True,{"direction": "boolean", "value": True})== "meets"

def test_deviation():
    assert validate_criterion(15,{"direction": "lower", "value": 10})== "deviation"
    assert validate_criterion(5,{"direction": "higher", "value": 10})== "deviation"
    assert validate_criterion(False,{"direction": "boolean", "value": True})== "deviation"

def test_unknown():
    assert validate_criterion(None,{"direction": "lower", "value": 10})== "unknown"


test_lower()
test_higher()
test_boolean()
test_deviation()

test_unknown()


print("All tests passed successfully!")
