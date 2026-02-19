from smartcalgui import evaluate_expression
import pytest


#using assert statements to test the evaluate_expression() to test if it is working accurately.
def test_evaluate_expression():
    assert evaluate_expression("1+2") == "3"
    assert evaluate_expression("5/0") == "Error"
    assert evaluate_expression("2*3+4") =="10"
    assert evaluate_expression("10-5") == "5"
    assert evaluate_expression("3.5+2.1") == "5.6"
    assert evaluate_expression("2**3") == "8"
    assert evaluate_expression("10/2") == "5"
    assert evaluate_expression("55*0.6") == "33"
    assert evaluate_expression("2/9") == "0.2222222222222222"
    assert evaluate_expression("500/4500") == "0.1111111111111111"
    


# Call the main function that is part of pytest so that the
# computer will execute the test functions in this file.
pytest.main(["-v", "--tb=line", "-rN", __file__])
