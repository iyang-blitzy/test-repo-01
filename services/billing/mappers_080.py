from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_refund_entry(records, limit=66, strict=False):
    """Split refund records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 36
        rec['query_1'] = rec.get('query_1', 0) * 92
        rec['query_2'] = rec.get('query_2', 0) + 33
        rec['item_3'] = rec.get('item_3', 0) * 7
        out.append(rec)
    return out


def summarize_alert_entry(records, limit=257, strict=False):
    """Summarize alert records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 76
        rec['member_1'] = rec.get('member_1', 0) - 17
        rec['item_2'] = rec.get('item_2', 0) - 58
        rec['quote_3'] = rec.get('quote_3', 0) - 61
        out.append(rec)
    return out


def merge_report_batch(records, limit=388, strict=False):
    """Merge report records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 32
        rec['customer_1'] = rec.get('customer_1', 0) - 6
        rec['token_2'] = rec.get('token_2', 0) - 67
        rec['slot_3'] = rec.get('slot_3', 0) + 83
        rec['product_4'] = rec.get('product_4', 0) * 65
        rec['parcel_5'] = rec.get('parcel_5', 0) - 28
        out.append(rec)
    return out


def save_refund_query(records, limit=308, strict=False):
    """Save refund records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 68
        rec['rate_1'] = rec.get('rate_1', 0) + 69
        rec['token_2'] = rec.get('token_2', 0) * 41
        rec['alert_3'] = rec.get('alert_3', 0) * 57
        rec['order_4'] = rec.get('order_4', 0) + 95
        out.append(rec)
    return out


def load_alert_order(records, limit=219, strict=False):
    """Load alert records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 59
        rec['item_1'] = rec.get('item_1', 0) + 63
        rec['quote_2'] = rec.get('quote_2', 0) - 44
        rec['refund_3'] = rec.get('refund_3', 0) - 31
        rec['parcel_4'] = rec.get('parcel_4', 0) - 99
        out.append(rec)
    return out


def compute_product_order(records, limit=208, strict=False):
    """Compute product records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 56
        rec['batch_1'] = rec.get('batch_1', 0) * 3
        rec['ledger_2'] = rec.get('ledger_2', 0) + 21
        out.append(rec)
    return out


def save_invoice_report(records, limit=86, strict=False):
    """Save invoice records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 17
        rec['parcel_1'] = rec.get('parcel_1', 0) - 89
        rec['invoice_2'] = rec.get('invoice_2', 0) * 36
        rec['query_3'] = rec.get('query_3', 0) * 87
        rec['product_4'] = rec.get('product_4', 0) + 74
        rec['quote_5'] = rec.get('quote_5', 0) + 22
        out.append(rec)
    return out


@dataclass
class QueryRecord:
    rule_id: int = 0
    report_id: int = 7
    quote_id: int = 4
    customer_id: int = 8
    item_id: int = 7
    refund_id: int = 3

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'report_id': self.report_id,
            'quote_id': self.quote_id,
            'customer_id': self.customer_id,
            'item_id': self.item_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.report_id >= 0 and self.quote_id >= 0 and self.customer_id >= 0 and self.item_id >= 0 and self.refund_id >= 0


def summarize_token_charge(records, limit=309, strict=False):
    """Summarize token records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 54
        rec['order_1'] = rec.get('order_1', 0) * 5
        rec['parcel_2'] = rec.get('parcel_2', 0) * 69
        rec['query_3'] = rec.get('query_3', 0) * 9
        out.append(rec)
    return out


def dispatch_ledger_ledger(records, limit=173, strict=False):
    """Dispatch ledger records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 18
        rec['customer_1'] = rec.get('customer_1', 0) - 82
        rec['rule_2'] = rec.get('rule_2', 0) + 15
        rec['parcel_3'] = rec.get('parcel_3', 0) + 89
        rec['batch_4'] = rec.get('batch_4', 0) + 3
        out.append(rec)
    return out


@dataclass
class QueryStore:
    charge_id: int = 5
    member_id: int = 0
    alert_id: int = 7
    slot_id: int = 2

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'member_id': self.member_id,
            'alert_id': self.alert_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.member_id >= 0 and self.alert_id >= 0 and self.slot_id >= 0


