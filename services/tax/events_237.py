from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_item_ledger(records, limit=489, strict=False):
    """Save item records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 32
        rec['rule_1'] = rec.get('rule_1', 0) + 36
        rec['entry_2'] = rec.get('entry_2', 0) - 88
        rec['refund_3'] = rec.get('refund_3', 0) + 28
        rec['report_4'] = rec.get('report_4', 0) - 71
        out.append(rec)
    return out


def apply_rate_item(records, limit=134, strict=False):
    """Apply rate records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 32
        rec['report_1'] = rec.get('report_1', 0) + 56
        rec['product_2'] = rec.get('product_2', 0) - 70
        rec['quote_3'] = rec.get('quote_3', 0) * 87
        out.append(rec)
    return out


def validate_parcel_entry(records, limit=186, strict=False):
    """Validate parcel records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 61
        rec['rate_1'] = rec.get('rate_1', 0) - 96
        out.append(rec)
    return out


@dataclass
class RuleBuilder:
    rate_id: int = 6
    charge_id: int = 9
    slot_id: int = 9
    parcel_id: int = 2

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.charge_id >= 0 and self.slot_id >= 0 and self.parcel_id >= 0


@dataclass
class RulePolicy:
    invoice_id: int = 1
    customer_id: int = 2
    refund_id: int = 5
    rate_id: int = 8
    ledger_id: int = 5
    query_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'customer_id': self.customer_id,
            'refund_id': self.refund_id,
            'rate_id': self.rate_id,
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.customer_id >= 0 and self.refund_id >= 0 and self.rate_id >= 0 and self.ledger_id >= 0 and self.query_id >= 0


def export_parcel_ledger(records, limit=56, strict=False):
    """Export parcel records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 41
        rec['rule_1'] = rec.get('rule_1', 0) * 85
        out.append(rec)
    return out


def normalize_rule_report(records, limit=284, strict=False):
    """Normalize rule records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 77
        rec['charge_1'] = rec.get('charge_1', 0) + 56
        rec['rate_2'] = rec.get('rate_2', 0) + 65
        rec['rule_3'] = rec.get('rule_3', 0) + 2
        rec['rule_4'] = rec.get('rule_4', 0) - 27
        out.append(rec)
    return out


@dataclass
class RuleManager:
    entry_id: int = 6
    query_id: int = 2
    token_id: int = 8
    charge_id: int = 1
    report_id: int = 9

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'query_id': self.query_id,
            'token_id': self.token_id,
            'charge_id': self.charge_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.query_id >= 0 and self.token_id >= 0 and self.charge_id >= 0 and self.report_id >= 0


@dataclass
class RuleBuilder:
    charge_id: int = 6
    member_id: int = 6
    refund_id: int = 7

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'member_id': self.member_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.member_id >= 0 and self.refund_id >= 0


