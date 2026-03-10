import os

def test_filtering_logic():
    output_path = "/app/output.txt"
    # Check if file exists
    assert os.path.exists(output_path), f"File {output_path} not found"
    
    with open(output_path, "r") as f:
        content = f.read().splitlines()
    
    # Clean whitespace and sort for reliable comparison
    results = sorted([line.strip() for line in content if line.strip()])
    expected = sorted(["Mechanical Keyboard", "Monitor Stand"])
    
    assert results == expected, f"Expected {expected}, but got {results}"