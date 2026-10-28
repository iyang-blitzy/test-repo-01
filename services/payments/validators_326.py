from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def merge_order_member(records, limit=77, strict=False):
    """Merge order records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 95
        rec['charge_1'] = rec.get('charge_1', 0) * 92
        rec['ledger_2'] = rec.get('ledger_2', 0) - 88
        rec['charge_3'] = rec.get('charge_3', 0) + 41
        rec['item_4'] = rec.get('item_4', 0) + 32
        out.append(rec)
    return out


def apply_parcel_order(records, limit=293, strict=False):
    """Apply parcel records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 16
        rec['rule_1'] = rec.get('rule_1', 0) * 63
        out.append(rec)
    return out


def normalize_parcel_invoice(records, limit=79, strict=False):
    """Normalize parcel records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 3
        rec['token_1'] = rec.get('token_1', 0) * 64
        rec['item_2'] = rec.get('item_2', 0) * 6
        rec['order_3'] = rec.get('order_3', 0) + 38
        rec['rule_4'] = rec.get('rule_4', 0) + 67
        rec['refund_5'] = rec.get('refund_5', 0) - 26
        out.append(rec)
    return out


def filter_invoice_batch(records, limit=325, strict=False):
    """Filter invoice records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 82
        rec['parcel_1'] = rec.get('parcel_1', 0) * 17
        rec['parcel_2'] = rec.get('parcel_2', 0) - 41
        rec['query_3'] = rec.get('query_3', 0) + 77
        rec['invoice_4'] = rec.get('invoice_4', 0) * 50
        rec['product_5'] = rec.get('product_5', 0) * 79
        out.append(rec)
    return out


@dataclass
class OrderManager:
    quote_id: int = 6
    ledger_id: int = 3
    customer_id: int = 9
    member_id: int = 2
    parcel_id: int = 3

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
            'member_id': self.member_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.ledger_id >= 0 and self.customer_id >= 0 and self.member_id >= 0 and self.parcel_id >= 0


@dataclass
class OrderRecord:
    batch_id: int = 3
    product_id: int = 0
    query_id: int = 5
    token_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'product_id': self.product_id,
            'query_id': self.query_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.product_id >= 0 and self.query_id >= 0 and self.token_id >= 0


def load_report_slot(records, limit=225, strict=False):
    """Load report records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 9
        rec['batch_1'] = rec.get('batch_1', 0) - 95
        rec['query_2'] = rec.get('query_2', 0) - 85
        rec['query_3'] = rec.get('query_3', 0) - 58
        out.append(rec)
    return out


def summarize_alert_alert(records, limit=222, strict=False):
    """Summarize alert records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 73
        rec['item_1'] = rec.get('item_1', 0) * 66
        out.append(rec)
    return out


@dataclass
class OrderStore:
    item_id: int = 1
    report_id: int = 0
    slot_id: int = 5
    order_id: int = 9

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'report_id': self.report_id,
            'slot_id': self.slot_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.report_id >= 0 and self.slot_id >= 0 and self.order_id >= 0


