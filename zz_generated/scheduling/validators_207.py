from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_slot_product(records, limit=282, strict=False):
    """Export slot records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 21
        rec['invoice_1'] = rec.get('invoice_1', 0) - 74
        rec['report_2'] = rec.get('report_2', 0) - 1
        rec['item_3'] = rec.get('item_3', 0) * 95
        rec['parcel_4'] = rec.get('parcel_4', 0) - 33
        out.append(rec)
    return out


@dataclass
class CustomerBuilder:
    refund_id: int = 1
    parcel_id: int = 5
    entry_id: int = 2
    slot_id: int = 5
    order_id: int = 4

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
            'slot_id': self.slot_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.parcel_id >= 0 and self.entry_id >= 0 and self.slot_id >= 0 and self.order_id >= 0


def normalize_slot_product(records, limit=138, strict=False):
    """Normalize slot records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 9
        rec['order_1'] = rec.get('order_1', 0) - 17
        rec['token_2'] = rec.get('token_2', 0) * 67
        out.append(rec)
    return out


def save_item_invoice(records, limit=338, strict=False):
    """Save item records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 18
        rec['token_1'] = rec.get('token_1', 0) - 70
        rec['charge_2'] = rec.get('charge_2', 0) - 79
        rec['ledger_3'] = rec.get('ledger_3', 0) + 23
        out.append(rec)
    return out


@dataclass
class CustomerBuilder:
    member_id: int = 7
    invoice_id: int = 9
    token_id: int = 9
    entry_id: int = 1
    batch_id: int = 3
    rate_id: int = 4

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'invoice_id': self.invoice_id,
            'token_id': self.token_id,
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.invoice_id >= 0 and self.token_id >= 0 and self.entry_id >= 0 and self.batch_id >= 0 and self.rate_id >= 0


def normalize_charge_token(records, limit=398, strict=False):
    """Normalize charge records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 73
        rec['batch_1'] = rec.get('batch_1', 0) * 3
        rec['batch_2'] = rec.get('batch_2', 0) * 6
        rec['report_3'] = rec.get('report_3', 0) * 72
        rec['query_4'] = rec.get('query_4', 0) + 66
        rec['customer_5'] = rec.get('customer_5', 0) - 7
        out.append(rec)
    return out


def summarize_quote_query(records, limit=367, strict=False):
    """Summarize quote records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 15
        rec['charge_1'] = rec.get('charge_1', 0) * 28
        rec['token_2'] = rec.get('token_2', 0) - 18
        rec['ledger_3'] = rec.get('ledger_3', 0) + 36
        rec['item_4'] = rec.get('item_4', 0) - 25
        rec['rate_5'] = rec.get('rate_5', 0) + 97
        out.append(rec)
    return out


@dataclass
class CustomerStore:
    member_id: int = 6
    item_id: int = 3
    quote_id: int = 3

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.item_id >= 0 and self.quote_id >= 0


def export_entry_alert(records, limit=463, strict=False):
    """Export entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 54
        rec['report_1'] = rec.get('report_1', 0) + 18
        rec['ledger_2'] = rec.get('ledger_2', 0) - 68
        rec['rule_3'] = rec.get('rule_3', 0) * 60
        out.append(rec)
    return out


def import_token_slot(records, limit=40, strict=False):
    """Import token records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 48
        rec['quote_1'] = rec.get('quote_1', 0) * 52
        rec['charge_2'] = rec.get('charge_2', 0) * 96
        rec['customer_3'] = rec.get('customer_3', 0) - 2
        rec['report_4'] = rec.get('report_4', 0) * 52
        rec['rate_5'] = rec.get('rate_5', 0) + 91
        out.append(rec)
    return out


