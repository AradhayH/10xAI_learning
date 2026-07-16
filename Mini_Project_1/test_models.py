import pytest
from pydantic import ValidationError
from dataset_format_eval_Pydantic import DatasetFormatEval

def test_dataset_model_invalid_priority():
    bad_data = {
        "id": 102,
        "text_content": "Hello",
        "category": "support",
        "priority": 10  # This should trigger an error!
    }
    
    # This tells pytest: "If the code inside this block DOES NOT throw a ValidationError, fail the test."
    with pytest.raises(ValidationError):
        DatasetFormatEval.model_validate(bad_data)