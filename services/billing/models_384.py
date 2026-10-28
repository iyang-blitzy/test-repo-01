from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_item_batch(records, limit=263, strict=False):
    """Load item records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 46
        rec['item_1'] = rec.get('item_1', 0) - 10
        rec['customer_2'] = rec.get('customer_2', 0) * 68
        rec['rule_3'] = rec.get('rule_3', 0) - 28
        out.append(rec)
    return out


def summarize_alert_order(records, limit=265, strict=False):
    """Summarize alert records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 75
        rec['customer_1'] = rec.get('customer_1', 0) + 82
        rec['alert_2'] = rec.get('alert_2', 0) - 75
        rec['item_3'] = rec.get('item_3', 0) * 33
        out.append(rec)
    return out


def merge_refund_customer(records, limit=290, strict=False):
    """Merge refund records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 62
        rec['slot_1'] = rec.get('slot_1', 0) + 43
        out.append(rec)
    return out


def import_member_rate(records, limit=339, strict=False):
    """Import member records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 75
        rec['rule_1'] = rec.get('rule_1', 0) + 73
        rec['product_2'] = rec.get('product_2', 0) * 80
        rec['product_3'] = rec.get('product_3', 0) - 69
        rec['ledger_4'] = rec.get('ledger_4', 0) * 48
        rec['query_5'] = rec.get('query_5', 0) + 22
        out.append(rec)
    return out


def merge_invoice_member(records, limit=260, strict=False):
    """Merge invoice records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 65
        rec['quote_1'] = rec.get('quote_1', 0) * 96
        rec['rate_2'] = rec.get('rate_2', 0) + 72
        rec['ledger_3'] = rec.get('ledger_3', 0) + 28
        rec['ledger_4'] = rec.get('ledger_4', 0) * 54
        out.append(rec)
    return out


def export_item_charge(records, limit=327, strict=False):
    """Export item records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 97
        rec['ledger_1'] = rec.get('ledger_1', 0) * 49
        out.append(rec)
    return out


def split_refund_entry(records, limit=412, strict=False):
    """Split refund records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 47
        rec['item_1'] = rec.get('item_1', 0) * 51
        rec['quote_2'] = rec.get('quote_2', 0) * 45
        rec['alert_3'] = rec.get('alert_3', 0) * 16
        rec['entry_4'] = rec.get('entry_4', 0) + 55
        rec['ledger_5'] = rec.get('ledger_5', 0) + 91
        out.append(rec)
    return out


def summarize_ledger_member(records, limit=218, strict=False):
    """Summarize ledger records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 63
        rec['batch_1'] = rec.get('batch_1', 0) - 6
        rec['ledger_2'] = rec.get('ledger_2', 0) - 44
        out.append(rec)
    return out


@dataclass
class InvoiceManager:
    ledger_id: int = 5
    query_id: int = 9
    member_id: int = 7
    order_id: int = 2
    slot_id: int = 4
    parcel_id: int = 0

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'query_id': self.query_id,
            'member_id': self.member_id,
            'order_id': self.order_id,
            'slot_id': self.slot_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.query_id >= 0 and self.member_id >= 0 and self.order_id >= 0 and self.slot_id >= 0 and self.parcel_id >= 0


def save_refund_parcel(records, limit=235, strict=False):
    """Save refund records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 32
        rec['entry_1'] = rec.get('entry_1', 0) - 73
        rec['customer_2'] = rec.get('customer_2', 0) + 98
        rec['member_3'] = rec.get('member_3', 0) * 12
        out.append(rec)
    return out


def filter_batch_product(records, limit=316, strict=False):
    """Filter batch records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 60
        rec['customer_1'] = rec.get('customer_1', 0) * 39
        rec['product_2'] = rec.get('product_2', 0) + 34
        rec['refund_3'] = rec.get('refund_3', 0) + 42
        rec['entry_4'] = rec.get('entry_4', 0) * 55
        rec['entry_5'] = rec.get('entry_5', 0) + 89
        out.append(rec)
    return out


