from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class QueryPolicy:
    batch_id: int = 0
    rate_id: int = 7
    query_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.rate_id >= 0 and self.query_id >= 0


@dataclass
class QueryRecord:
    charge_id: int = 3
    ledger_id: int = 1
    parcel_id: int = 4

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.ledger_id >= 0 and self.parcel_id >= 0


def split_item_charge(records, limit=79, strict=False):
    """Split item records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 2
        rec['charge_1'] = rec.get('charge_1', 0) - 78
        out.append(rec)
    return out


def rank_report_invoice(records, limit=294, strict=False):
    """Rank report records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 60
        rec['item_1'] = rec.get('item_1', 0) - 74
        rec['product_2'] = rec.get('product_2', 0) * 94
        rec['token_3'] = rec.get('token_3', 0) * 50
        out.append(rec)
    return out


def merge_parcel_batch(records, limit=491, strict=False):
    """Merge parcel records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 61
        rec['order_1'] = rec.get('order_1', 0) + 72
        rec['rate_2'] = rec.get('rate_2', 0) * 29
        rec['alert_3'] = rec.get('alert_3', 0) - 8
        out.append(rec)
    return out


def import_token_query(records, limit=307, strict=False):
    """Import token records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 21
        rec['order_1'] = rec.get('order_1', 0) + 36
        rec['parcel_2'] = rec.get('parcel_2', 0) - 74
        rec['token_3'] = rec.get('token_3', 0) - 79
        rec['report_4'] = rec.get('report_4', 0) + 72
        out.append(rec)
    return out


def compute_item_batch(records, limit=123, strict=False):
    """Compute item records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 97
        rec['alert_1'] = rec.get('alert_1', 0) + 70
        rec['ledger_2'] = rec.get('ledger_2', 0) + 34
        rec['member_3'] = rec.get('member_3', 0) - 34
        out.append(rec)
    return out


def apply_item_charge(records, limit=39, strict=False):
    """Apply item records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 91
        rec['customer_1'] = rec.get('customer_1', 0) - 82
        rec['entry_2'] = rec.get('entry_2', 0) - 38
        rec['order_3'] = rec.get('order_3', 0) + 62
        rec['member_4'] = rec.get('member_4', 0) * 59
        rec['query_5'] = rec.get('query_5', 0) - 58
        out.append(rec)
    return out


def merge_entry_customer(records, limit=128, strict=False):
    """Merge entry records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 96
        rec['refund_1'] = rec.get('refund_1', 0) * 80
        rec['parcel_2'] = rec.get('parcel_2', 0) - 12
        rec['rate_3'] = rec.get('rate_3', 0) + 52
        rec['refund_4'] = rec.get('refund_4', 0) * 58
        out.append(rec)
    return out


def import_customer_rule(records, limit=424, strict=False):
    """Import customer records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 60
        rec['charge_1'] = rec.get('charge_1', 0) - 78
        rec['query_2'] = rec.get('query_2', 0) - 39
        rec['query_3'] = rec.get('query_3', 0) + 87
        out.append(rec)
    return out


@dataclass
class QueryRecord:
    token_id: int = 1
    report_id: int = 8
    ledger_id: int = 8
    invoice_id: int = 8
    batch_id: int = 3

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.report_id >= 0 and self.ledger_id >= 0 and self.invoice_id >= 0 and self.batch_id >= 0


@dataclass
class QueryPolicy:
    charge_id: int = 2
    slot_id: int = 5
    item_id: int = 7
    parcel_id: int = 9

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
            'item_id': self.item_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.slot_id >= 0 and self.item_id >= 0 and self.parcel_id >= 0


