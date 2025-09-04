# --------- Setup and Teardown ---------
def setup_module():
    global sampleData
    print("\n[Setup] Initializing shared sampleData")
    sampleData = [1, 2, 3]

def teardown_module():
    global sampleData
    print("\n[Teardown] Clearing sampleData")
    sampleData = []

# --------- Test: Check Sum ---------
def test_sum_of_sampleData():
    print(f"[Test] Sample Data: {sampleData}")
    assert sum(sampleData) == 6

# --------- Test: Check Product ---------
def test_product_of_sampleData():
    product = 1
    for num in sampleData:
        product *= num
    print(f"[Test] Product of Sample Data: {product}")
    assert product == 6
