"""Explicitly mapped synthetic CSV, not an official form parser."""
import csv, io
from packages.tax_engine.engine import money

def parse_csv(content, document_id):
    if len(content.encode('utf-8')) > 1_000_000: raise ValueError('File exceeds 1 MB')
    if not document_id or len(document_id) > 128: raise ValueError('Invalid document identifier')
    reader = csv.DictReader(io.StringIO(content, newline=''))
    if reader.fieldnames != ['category', 'amount']: raise ValueError('Expected category,amount columns')
    result = []
    for row in reader:
        if len(result) >= 10000: raise ValueError('Too many rows')
        if None in row or row['category'] not in ('salary','interest','deduction_80c'):
            raise ValueError('Unsupported row')
        amount = money(row['amount'])
        result.append({'document_id':document_id,'row':reader.line_num,'original_text':row['amount'], 'value':str(amount), 'category':row['category'], 'method':'mapped_csv','confidence':'unverified','verified':False})
    return result
