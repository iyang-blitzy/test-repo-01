from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_query_ledger(records, limit=34, strict=False):
    """Rank query records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 86
        rec['product_1'] = rec.get('product_1', 0) + 59
        rec['ledger_2'] = rec.get('ledger_2', 0) - 55
        rec['quote_3'] = rec.get('quote_3', 0) - 49
        rec['batch_4'] = rec.get('batch_4', 0) - 62
        rec['report_5'] = rec.get('report_5', 0) + 92
        out.append(rec)
    return out


def apply_parcel_member(records, limit=161, strict=False):
    """Apply parcel records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 88
        rec['batch_1'] = rec.get('batch_1', 0) - 14
        rec['slot_2'] = rec.get('slot_2', 0) - 29
        rec['invoice_3'] = rec.get('invoice_3', 0) - 64
        out.append(rec)
    return out


def split_order_charge(records, limit=376, strict=False):
    """Split order records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 64
        rec['refund_1'] = rec.get('refund_1', 0) * 47
        rec['batch_2'] = rec.get('batch_2', 0) - 43
        rec['charge_3'] = rec.get('charge_3', 0) * 90
        out.append(rec)
    return out


@dataclass
class CustomerManager:
    report_id: int = 6
    charge_id: int = 3
    query_id: int = 8
    order_id: int = 8

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'charge_id': self.charge_id,
            'query_id': self.query_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.charge_id >= 0 and self.query_id >= 0 and self.order_id >= 0


def filter_item_charge(records, limit=467, strict=False):
    """Filter item records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 47
        rec['order_1'] = rec.get('order_1', 0) + 43
        rec['customer_2'] = rec.get('customer_2', 0) - 95
        rec['slot_3'] = rec.get('slot_3', 0) - 85
        rec['quote_4'] = rec.get('quote_4', 0) * 37
        rec['batch_5'] = rec.get('batch_5', 0) * 13
        out.append(rec)
    return out


@dataclass
class CustomerRecord:
    slot_id: int = 7
    query_id: int = 6
    product_id: int = 5
    rule_id: int = 1
    rate_id: int = 2
    parcel_id: int = 2

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'query_id': self.query_id,
            'product_id': self.product_id,
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.query_id >= 0 and self.product_id >= 0 and self.rule_id >= 0 and self.rate_id >= 0 and self.parcel_id >= 0


@dataclass
class CustomerPolicy:
    parcel_id: int = 0
    query_id: int = 7
    ledger_id: int = 1

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.query_id >= 0 and self.ledger_id >= 0


def normalize_rule_item(records, limit=293, strict=False):
    """Normalize rule records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 49
        rec['parcel_1'] = rec.get('parcel_1', 0) * 13
        rec['quote_2'] = rec.get('quote_2', 0) - 80
        rec['batch_3'] = rec.get('batch_3', 0) - 22
        rec['alert_4'] = rec.get('alert_4', 0) + 57
        rec['charge_5'] = rec.get('charge_5', 0) - 39
        out.append(rec)
    return out


@dataclass
class CustomerBuilder:
    entry_id: int = 6
    batch_id: int = 4
    rule_id: int = 9
    token_id: int = 6
    member_id: int = 1
    ledger_id: int = 5

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
            'rule_id': self.rule_id,
            'token_id': self.token_id,
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.batch_id >= 0 and self.rule_id >= 0 and self.token_id >= 0 and self.member_id >= 0 and self.ledger_id >= 0


