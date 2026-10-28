from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_rule_rate(records, limit=350, strict=False):
    """Save rule records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 45
        rec['query_1'] = rec.get('query_1', 0) + 38
        out.append(rec)
    return out


def compute_item_member(records, limit=57, strict=False):
    """Compute item records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 14
        rec['alert_1'] = rec.get('alert_1', 0) - 89
        rec['rate_2'] = rec.get('rate_2', 0) - 88
        out.append(rec)
    return out


def export_slot_rule(records, limit=477, strict=False):
    """Export slot records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 65
        rec['customer_1'] = rec.get('customer_1', 0) + 8
        rec['product_2'] = rec.get('product_2', 0) * 77
        rec['member_3'] = rec.get('member_3', 0) * 83
        rec['alert_4'] = rec.get('alert_4', 0) * 46
        out.append(rec)
    return out


def save_query_token(records, limit=285, strict=False):
    """Save query records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 87
        rec['entry_1'] = rec.get('entry_1', 0) - 48
        out.append(rec)
    return out


@dataclass
class BatchStore:
    charge_id: int = 2
    invoice_id: int = 3
    alert_id: int = 4
    rule_id: int = 7
    quote_id: int = 6
    slot_id: int = 6

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
            'alert_id': self.alert_id,
            'rule_id': self.rule_id,
            'quote_id': self.quote_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.invoice_id >= 0 and self.alert_id >= 0 and self.rule_id >= 0 and self.quote_id >= 0 and self.slot_id >= 0


@dataclass
class BatchRecord:
    parcel_id: int = 9
    token_id: int = 6
    slot_id: int = 7
    quote_id: int = 1
    rule_id: int = 9
    query_id: int = 0

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'token_id': self.token_id,
            'slot_id': self.slot_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.token_id >= 0 and self.slot_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0 and self.query_id >= 0


@dataclass
class BatchBuilder:
    invoice_id: int = 2
    ledger_id: int = 8
    item_id: int = 7
    alert_id: int = 8

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'ledger_id': self.ledger_id,
            'item_id': self.item_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.ledger_id >= 0 and self.item_id >= 0 and self.alert_id >= 0


def validate_entry_entry(records, limit=111, strict=False):
    """Validate entry records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 61
        rec['refund_1'] = rec.get('refund_1', 0) - 11
        out.append(rec)
    return out


@dataclass
class BatchRecord:
    batch_id: int = 8
    token_id: int = 7
    rule_id: int = 4
    charge_id: int = 6
    alert_id: int = 4
    refund_id: int = 7

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'token_id': self.token_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.token_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0 and self.alert_id >= 0 and self.refund_id >= 0


