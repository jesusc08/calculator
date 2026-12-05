from batch_calculator import process_calculation

def test_process_calculation_add():
	assert process_calculation("add", "4", "6") == ("OK", 10, "")
