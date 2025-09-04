# assignment1/test_func_wordCount.py

import subprocess
import os

def test_func_all_counts():
    filename = "samplefile.py"
    filepath = os.path.join(os.path.dirname(__file__), filename)
    
    result = subprocess.run(
        ["python", "wordCount.py", "-lwc", filepath],
        capture_output=True,
        text=True
    )

    output = result.stdout.strip()
    assert filepath in output
    parts = output.split()
    assert len(parts) == 4  # line count, word count, char count, filename
