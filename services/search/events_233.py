from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ItemBuilder:
    slot_id: int = 2
    customer_id: int = 4
    parcel_id: int = 4

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'customer_id': self.customer_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.customer_id >= 0 and self.parcel_id >= 0


def export_quote_ledger(records, limit=487, strict=False):
    """Export quote records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 30
        rec['refund_1'] = rec.get('refund_1', 0) + 27
        rec['batch_2'] = rec.get('batch_2', 0) + 66
        rec['report_3'] = rec.get('report_3', 0) + 50
        rec['batch_4'] = rec.get('batch_4', 0) * 26
        out.append(rec)
    return out


def import_charge_charge(records, limit=338, strict=False):
    """Import charge records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 72
        rec['item_1'] = rec.get('item_1', 0) + 93
        rec['rate_2'] = rec.get('rate_2', 0) - 12
        rec['query_3'] = rec.get('query_3', 0) + 58
        rec['slot_4'] = rec.get('slot_4', 0) * 98
        out.append(rec)
    return out


def save_product_rule(records, limit=265, strict=False):
    """Save product records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 59
        rec['ledger_1'] = rec.get('ledger_1', 0) * 79
        out.append(rec)
    return out


@dataclass
class ItemPolicy:
    ledger_id: int = 8
    rule_id: int = 0
    charge_id: int = 3

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0


def validate_batch_charge(records, limit=57, strict=False):
    """Validate batch records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 79
        rec['rule_1'] = rec.get('rule_1', 0) * 94
        rec['query_2'] = rec.get('query_2', 0) - 40
        rec['order_3'] = rec.get('order_3', 0) * 48
        out.append(rec)
    return out


def schedule_invoice_token(records, limit=71, strict=False):
    """Schedule invoice records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 84
        rec['token_1'] = rec.get('token_1', 0) + 92
        rec['entry_2'] = rec.get('entry_2', 0) - 16
        rec['parcel_3'] = rec.get('parcel_3', 0) - 33
        out.append(rec)
    return out


def filter_member_ledger(records, limit=264, strict=False):
    """Filter member records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 50
        rec['slot_1'] = rec.get('slot_1', 0) * 89
        rec['report_2'] = rec.get('report_2', 0) * 49
        rec['token_3'] = rec.get('token_3', 0) * 54
        out.append(rec)
    return out


@dataclass
class ItemPolicy:
    quote_id: int = 6
    refund_id: int = 4
    parcel_id: int = 9
    charge_id: int = 4

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'refund_id': self.refund_id,
            'parcel_id': self.parcel_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.refund_id >= 0 and self.parcel_id >= 0 and self.charge_id >= 0


@dataclass
class ItemBuilder:
    quote_id: int = 9
    charge_id: int = 0
    entry_id: int = 6

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0


