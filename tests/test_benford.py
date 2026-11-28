from finforensic_benford_analyzer.benford import analyze

def test_natural_distribution():
    rows = [{"amount": 1}, {"amount": 2}, {"amount": 3}, {"amount": 100}]
    result = analyze(rows)
    assert set(result["observed"]) == set(range(1, 10))
    assert 0 <= result["mad"] <= 1

def test_empty():
    assert analyze([])["mad"] is None
