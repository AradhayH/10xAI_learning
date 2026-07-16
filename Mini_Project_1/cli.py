import typer
import asyncio
import csv
from loguru import logger
from dataset_format_eval_Pydantic import DatasetFormatEval
from Concurrency_engine import process_all_items
from pydantic import ValidationError
# You will also import your logger, your Pydantic models, and your async manager here

app = typer.Typer()

@app.command()
def process_data(file_path: str = typer.Option(..., "--file", help="Path to the CSV file")):
    # 1. Initialize Loguru here
    logger.add("app.log")
    # 2. Open the file using Python's standard 'csv' module
    logger.info(f"Processing file: {file_path}")
    valid_items=[]
    with open(file_path) as f:
        reader = csv.DictReader(f)
        
    # 3. Create your empty list for valid rows
    # valid_items = []
        for row in reader:
            try:
                model_instance = DatasetFormatEval.model_validate(row)
                valid_items.append(model_instance)
            except ValidationError as e:
                logger.error(f"Validation error for row {row}: {e}")
    # 4. Loop through the CSV rows. 
    # Wrap your Pydantic validation in a try/except block here!
    # If successful -> valid_items.append(model_instance)
    # If ValidationError -> log it, and do nothing (let the loop continue)
    
    # 5. Hand off to the async processor!
    # Because this CLI function is synchronous, you must bridge the gap:
    asyncio.run(process_all_items(valid_items))

if __name__ == "__main__":
    app()