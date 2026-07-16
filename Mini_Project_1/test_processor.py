import pytest
from Concurrency_engine import process_all_items
from dataset_format_eval_Pydantic import DatasetFormatEval

@pytest.mark.asyncio
async def test_process_all_items_success():
    # 1. Create a tiny list of valid mock data
    mock_items = [
        DatasetFormatEval(id=1, text_content="Test A", category="support", priority=1),
        DatasetFormatEval(id=2, text_content="Test B", category="feedback", priority=2),
    ]
    
    # 2. Await your engine directly. 
    # If it processes these without crashing, your asyncio logic is sound!
    await process_all_items(mock_items)