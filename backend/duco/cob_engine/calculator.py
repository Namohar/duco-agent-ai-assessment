from __future__ import annotations

from dataclasses import dataclass, asdict
from decimal import Decimal, ROUND_HALF_UP
from typing import Any

@dataclass
class Result:
    billed: Decimal
    allowed: Decimal | None
    deductible: Decimal
    copay: Decimal
    coinsurance: Decimal
    insurer_payment: Decimal
    member_responsibility: Decimal
    blocked: bool = False
    reason: str | None = None

def money(value: Any) -> Decimal:
    return Decimal(str(value)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

def calculate(billed, allowed, deductible_remaining, copay_percent, coinsurance_percent, remaining_limit):
    """Deterministic single-plan scenario. All percentages are 0..100; INR Decimal."""
    required=(allowed, deductible_remaining, copay_percent, coinsurance_percent, remaining_limit)
    if any(x is None for x in required):
        return Result(money(billed),None,Decimal(0),Decimal(0),Decimal(0),Decimal(0),Decimal(0),True,"cannot determine from supplied information; complete allowed amount, deductible, copay, coinsurance and remaining limit")
    b,a,d,cp,co,lim=map(money,(billed,allowed,deductible_remaining,copay_percent,coinsurance_percent,remaining_limit))
    if min(b,a,d,cp,co,lim)<0 or cp>100 or co>100: raise ValueError('Invalid nonnegative amount or percentage')
    base=min(a,b); ded=min(base,d); after=base-ded
    copay=min(after, money(after*cp/100)); after-=copay
    coins=min(after, money(after*co/100)); after-=coins
    pay=min(after,lim); member=money(b-pay)
    return Result(b,base,ded,copay,coins,pay,member)

def policy_order(claimant, plans):
    primary=[p['id'] for p in plans if p.get('employee')==claimant and p.get('cob_rule')=='employee_primary']
    if len(primary)!=1:return {"status":"undetermined","reason":"Explicit unique employee-primary COB rule is missing or conflicting."}
    return {"status":"determined_by_mock_rules","primary":primary[0],"secondary":next(p['id'] for p in plans if p['id']!=primary[0])}
