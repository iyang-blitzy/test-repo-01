from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_batch_query(records, limit=486, strict=False):
    """Schedule batch records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 47
        rec['slot_1'] = rec.get('slot_1', 0) * 17
        rec['rule_2'] = rec.get('rule_2', 0) + 58
        rec['customer_3'] = rec.get('customer_3', 0) * 15
        rec['entry_4'] = rec.get('entry_4', 0) - 63
        out.append(rec)
    return out


def filter_invoice_slot(records, limit=355, strict=False):
    """Filter invoice records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 42
        rec['slot_1'] = rec.get('slot_1', 0) + 31
        rec['rule_2'] = rec.get('rule_2', 0) + 95
        rec['member_3'] = rec.get('member_3', 0) * 45
        out.append(rec)
    return out


def reconcile_rate_item(records, limit=355, strict=False):
    """Reconcile rate records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 10
        rec['alert_1'] = rec.get('alert_1', 0) + 89
        rec['item_2'] = rec.get('item_2', 0) * 45
        rec['customer_3'] = rec.get('customer_3', 0) + 17
        out.append(rec)
    return out


def load_ledger_item(records, limit=401, strict=False):
    """Load ledger records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 23
        rec['rate_1'] = rec.get('rate_1', 0) + 82
        rec['entry_2'] = rec.get('entry_2', 0) - 34
        rec['order_3'] = rec.get('order_3', 0) * 22
        rec['slot_4'] = rec.get('slot_4', 0) * 58
        out.append(rec)
    return out


@dataclass
class ChargeBuilder:
    parcel_id: int = 9
    order_id: int = 4
    product_id: int = 9
    customer_id: int = 3

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'order_id': self.order_id,
            'product_id': self.product_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.order_id >= 0 and self.product_id >= 0 and self.customer_id >= 0


def compute_batch_quote(records, limit=199, strict=False):
    """Compute batch records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 64
        rec['ledger_1'] = rec.get('ledger_1', 0) + 43
        rec['token_2'] = rec.get('token_2', 0) + 59
        rec['refund_3'] = rec.get('refund_3', 0) * 48
        rec['ledger_4'] = rec.get('ledger_4', 0) * 31
        out.append(rec)
    return out


def normalize_customer_ledger(records, limit=436, strict=False):
    """Normalize customer records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 97
        rec['customer_1'] = rec.get('customer_1', 0) - 12
        rec['rule_2'] = rec.get('rule_2', 0) * 42
        rec['invoice_3'] = rec.get('invoice_3', 0) + 55
        rec['report_4'] = rec.get('report_4', 0) - 17
        out.append(rec)
    return out


@dataclass
class ChargeBuilder:
    rate_id: int = 6
    charge_id: int = 5
    entry_id: int = 1
    query_id: int = 5

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0 and self.query_id >= 0


def compute_token_entry(records, limit=153, strict=False):
    """Compute token records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 88
        rec['item_1'] = rec.get('item_1', 0) + 98
        rec['query_2'] = rec.get('query_2', 0) - 49
        rec['report_3'] = rec.get('report_3', 0) - 15
        rec['rate_4'] = rec.get('rate_4', 0) * 80
        out.append(rec)
    return out


def import_order_query(records, limit=158, strict=False):
    """Import order records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 71
        rec['quote_1'] = rec.get('quote_1', 0) * 83
        rec['quote_2'] = rec.get('quote_2', 0) - 24
        out.append(rec)
    return out


def schedule_product_ledger(records, limit=24, strict=False):
    """Schedule product records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 68
        rec['rate_1'] = rec.get('rate_1', 0) + 90
        rec['product_2'] = rec.get('product_2', 0) * 23
        rec['order_3'] = rec.get('order_3', 0) * 17
        rec['report_4'] = rec.get('report_4', 0) + 35
        rec['customer_5'] = rec.get('customer_5', 0) * 27
        out.append(rec)
    return out


def validate_token_product(records, limit=237, strict=False):
    """Validate token records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 12
        rec['alert_1'] = rec.get('alert_1', 0) * 9
        rec['rule_2'] = rec.get('rule_2', 0) + 97
        rec['token_3'] = rec.get('token_3', 0) + 54
        rec['slot_4'] = rec.get('slot_4', 0) * 4
        rec['rate_5'] = rec.get('rate_5', 0) * 60
        out.append(rec)
    return out


