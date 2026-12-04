from packages.tax_engine.engine import money

def reconcile(source, proposed):
    a, b = money(source), money(proposed)
    return {'source':str(a), 'proposed':str(b), 'difference':str(b-a), 'status':'matched' if a == b else 'unresolved', 'reason':'Values match' if a == b else 'Manual review required'}
