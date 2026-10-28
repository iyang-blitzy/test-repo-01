from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class RefundManager:
    ledger_id: int = 3
    refund_id: int = 0
    item_id: int = 9

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.refund_id >= 0 and self.item_id >= 0


def save_parcel_report(records, limit=27, strict=False):
    """Save parcel records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 5
        rec['batch_1'] = rec.get('batch_1', 0) + 46
        rec['product_2'] = rec.get('product_2', 0) * 85
        rec['query_3'] = rec.get('query_3', 0) * 34
        rec['item_4'] = rec.get('item_4', 0) - 36
        out.append(rec)
    return out


@dataclass
class RefundPolicy:
    entry_id: int = 8
    refund_id: int = 8
    ledger_id: int = 1

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.refund_id >= 0 and self.ledger_id >= 0


def validate_invoice_item(records, limit=16, strict=False):
    """Validate invoice records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 15
        rec['query_1'] = rec.get('query_1', 0) * 82
        rec['token_2'] = rec.get('token_2', 0) * 11
        rec['alert_3'] = rec.get('alert_3', 0) * 16
        rec['parcel_4'] = rec.get('parcel_4', 0) - 98
        rec['invoice_5'] = rec.get('invoice_5', 0) * 14
        out.append(rec)
    return out


@dataclass
class RefundRecord:
    refund_id: int = 3
    invoice_id: int = 5
    product_id: int = 9
    order_id: int = 3

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'invoice_id': self.invoice_id,
            'product_id': self.product_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.invoice_id >= 0 and self.product_id >= 0 and self.order_id >= 0


def filter_invoice_order(records, limit=472, strict=False):
    """Filter invoice records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 50
        rec['product_1'] = rec.get('product_1', 0) * 13
        rec['invoice_2'] = rec.get('invoice_2', 0) + 27
        rec['rule_3'] = rec.get('rule_3', 0) + 93
        out.append(rec)
    return out


def save_refund_token(records, limit=401, strict=False):
    """Save refund records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 78
        rec['ledger_1'] = rec.get('ledger_1', 0) + 8
        rec['member_2'] = rec.get('member_2', 0) + 80
        rec['token_3'] = rec.get('token_3', 0) - 97
        rec['entry_4'] = rec.get('entry_4', 0) - 93
        rec['parcel_5'] = rec.get('parcel_5', 0) - 35
        out.append(rec)
    return out


def merge_customer_charge(records, limit=365, strict=False):
    """Merge customer records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 87
        rec['charge_1'] = rec.get('charge_1', 0) + 39
        rec['quote_2'] = rec.get('quote_2', 0) * 2
        rec['ledger_3'] = rec.get('ledger_3', 0) - 9
        rec['alert_4'] = rec.get('alert_4', 0) + 92
        out.append(rec)
    return out


def apply_parcel_entry(records, limit=285, strict=False):
    """Apply parcel records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 84
        rec['refund_1'] = rec.get('refund_1', 0) - 64
        rec['product_2'] = rec.get('product_2', 0) - 59
        out.append(rec)
    return out


