from backend.duco.cob_engine.calculator import calculate, policy_order

def test_deductible_coinsurance_limit():
    r=calculate('1000','1000','100','10','20','500')
    assert r.deductible==100 and r.copay==90 and r.coinsurance==162 and r.insurer_payment==500

def test_missing_terms_block():
    assert calculate('1000',None,None,None,None,None).blocked

def test_order_requires_explicit_rule():
    ps=[{'id':'A','employee':'P'}, {'id':'B','employee':'A'}]
    assert policy_order('A',ps)['status']=='undetermined'
