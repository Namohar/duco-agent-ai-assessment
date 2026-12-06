from datetime import datetime, timezone

STATES=['RECEIVED','FILES_VALIDATED','DOCUMENTS_EXTRACTED','FACTS_NORMALIZED','POLICY_TERMS_LOADED','COB_ORDER_EVALUATED','CLAIM_SCENARIOS_CALCULATED','RESULTS_VALIDATED','HUMAN_REVIEW_REQUIRED','READY_TO_PRESENT','LETTERS_DRAFTED','CASE_COMPLETED']
class CaseAgent:
    """Bounded, auditable demo workflow. Stops on unresolved policy/evidence."""
    def __init__(self): self.state='RECEIVED'; self.audit=[]; self.retries=0
    def transition(self,state,detail):
        if state not in STATES: raise ValueError('unknown state')
        self.audit.append({'from':self.state,'to':state,'detail':detail,'at':datetime.now(timezone.utc).isoformat()}); self.state=state
    def review_extraction(self,confidence,required_missing):
        self.retries+=1
        if confidence<.7 and self.retries<3: self.transition('DOCUMENTS_EXTRACTED','bounded retry requested; low confidence')
        elif required_missing: self.transition('HUMAN_REVIEW_REQUIRED',{'missing':required_missing})
        else: self.transition('FACTS_NORMALIZED','evidence validation passed')
        return self.state
    def policy_check(self,complete):
        if not complete:self.transition('HUMAN_REVIEW_REQUIRED','missing policy terms; calculation blocked')
        else:self.transition('POLICY_TERMS_LOADED','fixtures loaded')
