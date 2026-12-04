def validate_worksheet(data, discrepancies):
    """This validates neither eligibility nor an official schema."""
    issues = [x for x in discrepancies if x.get('status') != 'matched']
    return {'status':'blocked' if issues else 'review_required', 'official_schema_validated':False, 'uploadable':False, 'unresolved_count':len(issues), 'message':'Internal worksheet only. ITR eligibility and official schema are not validated.'}
