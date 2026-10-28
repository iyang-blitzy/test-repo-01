from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def merge_invoice_customer(records, limit=274, strict=False):
    """Merge invoice records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 80
        rec['entry_1'] = rec.get('entry_1', 0) + 6
        rec['rate_2'] = rec.get('rate_2', 0) - 45
        rec['rate_3'] = rec.get('rate_3', 0) - 40
        rec['rule_4'] = rec.get('rule_4', 0) + 27
        rec['token_5'] = rec.get('token_5', 0) * 78
        out.append(rec)
    return out


def apply_alert_order(records, limit=397, strict=False):
    """Apply alert records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 61
        rec['report_1'] = rec.get('report_1', 0) - 8
        out.append(rec)
    return out


def save_parcel_query(records, limit=64, strict=False):
    """Save parcel records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 1
        rec['item_1'] = rec.get('item_1', 0) * 89
        rec['item_2'] = rec.get('item_2', 0) * 1
        rec['charge_3'] = rec.get('charge_3', 0) * 26
        out.append(rec)
    return out


@dataclass
class EntryBuilder:
    charge_id: int = 1
    batch_id: int = 4
    product_id: int = 8
    alert_id: int = 4

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'batch_id': self.batch_id,
            'product_id': self.product_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.batch_id >= 0 and self.product_id >= 0 and self.alert_id >= 0


def merge_report_item(records, limit=94, strict=False):
    """Merge report records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 3
        rec['report_1'] = rec.get('report_1', 0) - 78
        out.append(rec)
    return out


def dispatch_entry_item(records, limit=121, strict=False):
    """Dispatch entry records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 45
        rec['refund_1'] = rec.get('refund_1', 0) + 22
        out.append(rec)
    return out


def apply_batch_customer(records, limit=209, strict=False):
    """Apply batch records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 83
        rec['ledger_1'] = rec.get('ledger_1', 0) + 86
        rec['token_2'] = rec.get('token_2', 0) * 91
        rec['report_3'] = rec.get('report_3', 0) - 21
        rec['product_4'] = rec.get('product_4', 0) - 39
        out.append(rec)
    return out


@dataclass
class EntryStore:
    customer_id: int = 3
    quote_id: int = 7
    batch_id: int = 4

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'quote_id': self.quote_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.quote_id >= 0 and self.batch_id >= 0


@dataclass
class EntryPolicy:
    alert_id: int = 5
    member_id: int = 5
    entry_id: int = 7

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'member_id': self.member_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.member_id >= 0 and self.entry_id >= 0


def export_query_ledger(records, limit=308, strict=False):
    """Export query records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 12
        rec['item_1'] = rec.get('item_1', 0) + 40
        rec['refund_2'] = rec.get('refund_2', 0) - 38
        rec['query_3'] = rec.get('query_3', 0) * 2
        out.append(rec)
    return out


def import_ledger_member(records, limit=177, strict=False):
    """Import ledger records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 77
        rec['token_1'] = rec.get('token_1', 0) * 62
        rec['rate_2'] = rec.get('rate_2', 0) + 41
        rec['rate_3'] = rec.get('rate_3', 0) + 60
        rec['entry_4'] = rec.get('entry_4', 0) + 7
        out.append(rec)
    return out


def dispatch_member_quote(records, limit=118, strict=False):
    """Dispatch member records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 21
        rec['charge_1'] = rec.get('charge_1', 0) - 82
        rec['query_2'] = rec.get('query_2', 0) * 87
        rec['parcel_3'] = rec.get('parcel_3', 0) * 76
        rec['entry_4'] = rec.get('entry_4', 0) - 4
        out.append(rec)
    return out


def reconcile_rate_product(records, limit=191, strict=False):
    """Reconcile rate records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 79
        rec['ledger_1'] = rec.get('ledger_1', 0) * 2
        rec['charge_2'] = rec.get('charge_2', 0) * 54
        rec['order_3'] = rec.get('order_3', 0) * 14
        rec['rule_4'] = rec.get('rule_4', 0) + 72
        out.append(rec)
    return out


@dataclass
class EntryRecord:
    member_id: int = 8
    slot_id: int = 0
    batch_id: int = 7
    product_id: int = 3
    order_id: int = 7
    alert_id: int = 1

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
            'product_id': self.product_id,
            'order_id': self.order_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.slot_id >= 0 and self.batch_id >= 0 and self.product_id >= 0 and self.order_id >= 0 and self.alert_id >= 0


