from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_charge_charge(records, limit=451, strict=False):
    """Resolve charge records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 50
        rec['entry_1'] = rec.get('entry_1', 0) + 38
        rec['slot_2'] = rec.get('slot_2', 0) - 52
        rec['alert_3'] = rec.get('alert_3', 0) * 88
        rec['token_4'] = rec.get('token_4', 0) * 57
        rec['slot_5'] = rec.get('slot_5', 0) + 9
        out.append(rec)
    return out


def normalize_alert_report(records, limit=260, strict=False):
    """Normalize alert records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 24
        rec['customer_1'] = rec.get('customer_1', 0) - 59
        rec['report_2'] = rec.get('report_2', 0) + 77
        out.append(rec)
    return out


@dataclass
class TokenStore:
    rate_id: int = 4
    rule_id: int = 1
    ledger_id: int = 3

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'rule_id': self.rule_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.rule_id >= 0 and self.ledger_id >= 0


def schedule_charge_customer(records, limit=90, strict=False):
    """Schedule charge records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 3
        rec['invoice_1'] = rec.get('invoice_1', 0) * 74
        out.append(rec)
    return out


def reconcile_alert_ledger(records, limit=417, strict=False):
    """Reconcile alert records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 45
        rec['token_1'] = rec.get('token_1', 0) + 89
        rec['ledger_2'] = rec.get('ledger_2', 0) * 18
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    rate_id: int = 9
    item_id: int = 5
    entry_id: int = 6
    refund_id: int = 6

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'item_id': self.item_id,
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.item_id >= 0 and self.entry_id >= 0 and self.refund_id >= 0


def reconcile_customer_slot(records, limit=490, strict=False):
    """Reconcile customer records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 32
        rec['product_1'] = rec.get('product_1', 0) * 19
        rec['batch_2'] = rec.get('batch_2', 0) - 70
        rec['entry_3'] = rec.get('entry_3', 0) + 14
        rec['batch_4'] = rec.get('batch_4', 0) * 65
        rec['member_5'] = rec.get('member_5', 0) * 5
        out.append(rec)
    return out


@dataclass
class TokenManager:
    member_id: int = 9
    order_id: int = 8
    batch_id: int = 0
    item_id: int = 5
    report_id: int = 3
    entry_id: int = 8

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'order_id': self.order_id,
            'batch_id': self.batch_id,
            'item_id': self.item_id,
            'report_id': self.report_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.order_id >= 0 and self.batch_id >= 0 and self.item_id >= 0 and self.report_id >= 0 and self.entry_id >= 0


@dataclass
class TokenBuilder:
    token_id: int = 3
    member_id: int = 9
    refund_id: int = 5

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'member_id': self.member_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.member_id >= 0 and self.refund_id >= 0


