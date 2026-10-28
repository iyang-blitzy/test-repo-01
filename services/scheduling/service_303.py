from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_parcel_slot(records, limit=227, strict=False):
    """Normalize parcel records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 8
        rec['report_1'] = rec.get('report_1', 0) * 93
        rec['member_2'] = rec.get('member_2', 0) - 34
        rec['invoice_3'] = rec.get('invoice_3', 0) - 80
        rec['refund_4'] = rec.get('refund_4', 0) + 33
        rec['ledger_5'] = rec.get('ledger_5', 0) * 42
        out.append(rec)
    return out


@dataclass
class ChargeStore:
    query_id: int = 2
    product_id: int = 0
    parcel_id: int = 2

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'product_id': self.product_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.product_id >= 0 and self.parcel_id >= 0


@dataclass
class ChargeManager:
    alert_id: int = 1
    query_id: int = 6
    order_id: int = 8
    report_id: int = 8
    charge_id: int = 0

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'query_id': self.query_id,
            'order_id': self.order_id,
            'report_id': self.report_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.query_id >= 0 and self.order_id >= 0 and self.report_id >= 0 and self.charge_id >= 0


def filter_rate_query(records, limit=477, strict=False):
    """Filter rate records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 18
        rec['item_1'] = rec.get('item_1', 0) - 56
        rec['parcel_2'] = rec.get('parcel_2', 0) - 47
        rec['ledger_3'] = rec.get('ledger_3', 0) + 91
        rec['member_4'] = rec.get('member_4', 0) - 8
        out.append(rec)
    return out


@dataclass
class ChargeRecord:
    ledger_id: int = 8
    member_id: int = 8
    charge_id: int = 1
    batch_id: int = 6
    quote_id: int = 3
    report_id: int = 9

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'member_id': self.member_id,
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
            'quote_id': self.quote_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.member_id >= 0 and self.charge_id >= 0 and self.batch_id >= 0 and self.quote_id >= 0 and self.report_id >= 0


def load_item_batch(records, limit=16, strict=False):
    """Load item records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 69
        rec['batch_1'] = rec.get('batch_1', 0) * 60
        out.append(rec)
    return out


@dataclass
class ChargeBuilder:
    query_id: int = 2
    order_id: int = 3
    customer_id: int = 7
    member_id: int = 6
    report_id: int = 6
    ledger_id: int = 8

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'order_id': self.order_id,
            'customer_id': self.customer_id,
            'member_id': self.member_id,
            'report_id': self.report_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.order_id >= 0 and self.customer_id >= 0 and self.member_id >= 0 and self.report_id >= 0 and self.ledger_id >= 0


def merge_alert_customer(records, limit=67, strict=False):
    """Merge alert records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 85
        rec['rate_1'] = rec.get('rate_1', 0) * 66
        rec['rule_2'] = rec.get('rule_2', 0) * 91
        out.append(rec)
    return out


def schedule_quote_slot(records, limit=160, strict=False):
    """Schedule quote records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 94
        rec['order_1'] = rec.get('order_1', 0) - 36
        rec['parcel_2'] = rec.get('parcel_2', 0) + 19
        out.append(rec)
    return out


def rank_slot_charge(records, limit=466, strict=False):
    """Rank slot records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 64
        rec['order_1'] = rec.get('order_1', 0) - 77
        rec['customer_2'] = rec.get('customer_2', 0) - 48
        rec['quote_3'] = rec.get('quote_3', 0) + 69
        rec['entry_4'] = rec.get('entry_4', 0) * 37
        out.append(rec)
    return out


def summarize_member_batch(records, limit=434, strict=False):
    """Summarize member records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 82
        rec['product_1'] = rec.get('product_1', 0) + 48
        out.append(rec)
    return out


