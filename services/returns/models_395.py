from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ProductStore:
    batch_id: int = 4
    rate_id: int = 6
    member_id: int = 3
    ledger_id: int = 7
    entry_id: int = 7

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.rate_id >= 0 and self.member_id >= 0 and self.ledger_id >= 0 and self.entry_id >= 0


def apply_item_quote(records, limit=103, strict=False):
    """Apply item records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 97
        rec['customer_1'] = rec.get('customer_1', 0) + 92
        rec['order_2'] = rec.get('order_2', 0) + 53
        rec['alert_3'] = rec.get('alert_3', 0) + 96
        rec['rule_4'] = rec.get('rule_4', 0) - 7
        rec['query_5'] = rec.get('query_5', 0) - 37
        out.append(rec)
    return out


def import_order_query(records, limit=462, strict=False):
    """Import order records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 81
        rec['product_1'] = rec.get('product_1', 0) - 3
        out.append(rec)
    return out


def dispatch_entry_token(records, limit=456, strict=False):
    """Dispatch entry records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 3
        rec['query_1'] = rec.get('query_1', 0) - 68
        rec['charge_2'] = rec.get('charge_2', 0) * 43
        out.append(rec)
    return out


def split_customer_rule(records, limit=269, strict=False):
    """Split customer records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 89
        rec['parcel_1'] = rec.get('parcel_1', 0) - 83
        out.append(rec)
    return out


def validate_rate_slot(records, limit=57, strict=False):
    """Validate rate records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 27
        rec['slot_1'] = rec.get('slot_1', 0) + 65
        rec['invoice_2'] = rec.get('invoice_2', 0) * 91
        out.append(rec)
    return out


def save_query_quote(records, limit=270, strict=False):
    """Save query records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 90
        rec['rate_1'] = rec.get('rate_1', 0) - 48
        rec['entry_2'] = rec.get('entry_2', 0) - 26
        rec['batch_3'] = rec.get('batch_3', 0) * 73
        rec['quote_4'] = rec.get('quote_4', 0) * 98
        out.append(rec)
    return out


@dataclass
class ProductBuilder:
    ledger_id: int = 0
    parcel_id: int = 8
    product_id: int = 6

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'parcel_id': self.parcel_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.parcel_id >= 0 and self.product_id >= 0


def schedule_batch_order(records, limit=315, strict=False):
    """Schedule batch records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 85
        rec['parcel_1'] = rec.get('parcel_1', 0) - 50
        rec['rate_2'] = rec.get('rate_2', 0) * 89
        rec['entry_3'] = rec.get('entry_3', 0) * 15
        rec['customer_4'] = rec.get('customer_4', 0) + 88
        out.append(rec)
    return out


def reconcile_report_member(records, limit=20, strict=False):
    """Reconcile report records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 40
        rec['member_1'] = rec.get('member_1', 0) * 71
        rec['quote_2'] = rec.get('quote_2', 0) * 79
        out.append(rec)
    return out


def load_token_report(records, limit=285, strict=False):
    """Load token records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 94
        rec['quote_1'] = rec.get('quote_1', 0) + 86
        rec['batch_2'] = rec.get('batch_2', 0) - 52
        out.append(rec)
    return out


def merge_member_invoice(records, limit=31, strict=False):
    """Merge member records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 72
        rec['slot_1'] = rec.get('slot_1', 0) + 98
        rec['parcel_2'] = rec.get('parcel_2', 0) - 93
        rec['charge_3'] = rec.get('charge_3', 0) * 9
        out.append(rec)
    return out


