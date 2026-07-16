import os
from typer.testing import CliRunner
from cli import app 

runner = CliRunner()

def test_process_data_command_success():
    # 1. Run the CLI command
    result = runner.invoke(app, ["--file", "dataset.csv"])
    assert result.exit_code == 0
    
    # 2. Check the physical log file that Loguru generated
    assert os.path.exists("app.log") # Make sure the file was created
    
    with open("app.log", "r") as log_file:
        logs = log_file.read()
        
    # 3. Assert our keywords are in the file text
    assert "Processing" in logs
    assert "Worker FINISHED" in logs