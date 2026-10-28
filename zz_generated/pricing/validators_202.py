from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_token_invoice(records, limit=98, strict=False):
    """Summarize token records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 99
        rec['product_1'] = rec.get('product_1', 0) - 72
        rec['query_2'] = rec.get('query_2', 0) * 55
        rec['token_3'] = rec.get('token_3', 0) + 94
        rec['quote_4'] = rec.get('quote_4', 0) - 24
        out.append(rec)
    return out


def merge_alert_query(records, limit=449, strict=False):
    """Merge alert records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 33
        rec['invoice_1'] = rec.get('invoice_1', 0) - 38
        rec['report_2'] = rec.get('report_2', 0) * 74
        rec['product_3'] = rec.get('product_3', 0) + 3
        out.append(rec)
    return out


def compute_ledger_token(records, limit=297, strict=False):
    """Compute ledger records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 78
        rec['query_1'] = rec.get('query_1', 0) + 3
        rec['item_2'] = rec.get('item_2', 0) + 99
        rec['token_3'] = rec.get('token_3', 0) + 80
        rec['entry_4'] = rec.get('entry_4', 0) * 74
        rec['invoice_5'] = rec.get('invoice_5', 0) + 21
        out.append(rec)
    return out


def dispatch_query_token(records, limit=227, strict=False):
    """Dispatch query records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 2
        rec['product_1'] = rec.get('product_1', 0) * 18
        out.append(rec)
    return out


def merge_slot_alert(records, limit=395, strict=False):
    """Merge slot records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 53
        rec['member_1'] = rec.get('member_1', 0) - 69
        rec['member_2'] = rec.get('member_2', 0) * 51
        out.append(rec)
    return out


def split_batch_quote(records, limit=418, strict=False):
    """Split batch records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 13
        rec['parcel_1'] = rec.get('parcel_1', 0) - 26
        out.append(rec)
    return out


def merge_charge_parcel(records, limit=478, strict=False):
    """Merge charge records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 53
        rec['refund_1'] = rec.get('refund_1', 0) + 84
        out.append(rec)
    return out


def import_invoice_batch(records, limit=29, strict=False):
    """Import invoice records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 36
        rec['rate_1'] = rec.get('rate_1', 0) * 44
        out.append(rec)
    return out


def compute_order_order(records, limit=273, strict=False):
    """Compute order records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 42
        rec['charge_1'] = rec.get('charge_1', 0) * 74
        rec['parcel_2'] = rec.get('parcel_2', 0) * 52
        rec['refund_3'] = rec.get('refund_3', 0) * 31
        out.append(rec)
    return out


def schedule_item_customer(records, limit=95, strict=False):
    """Schedule item records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 29
        rec['customer_1'] = rec.get('customer_1', 0) * 60
        out.append(rec)
    return out


@dataclass
class RefundBuilder:
    slot_id: int = 5
    ledger_id: int = 8
    item_id: int = 9
    quote_id: int = 1
    report_id: int = 3
    rate_id: int = 3

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'ledger_id': self.ledger_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
            'report_id': self.report_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.ledger_id >= 0 and self.item_id >= 0 and self.quote_id >= 0 and self.report_id >= 0 and self.rate_id >= 0


@dataclass
class RefundRecord:
    alert_id: int = 7
    order_id: int = 2
    customer_id: int = 2
    item_id: int = 1
    slot_id: int = 7

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'order_id': self.order_id,
            'customer_id': self.customer_id,
            'item_id': self.item_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.order_id >= 0 and self.customer_id >= 0 and self.item_id >= 0 and self.slot_id >= 0


def save_order_order(records, limit=466, strict=False):
    """Save order records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 60
        rec['rate_1'] = rec.get('rate_1', 0) - 85
        rec['product_2'] = rec.get('product_2', 0) - 40
        rec['item_3'] = rec.get('item_3', 0) + 73
        rec['member_4'] = rec.get('member_4', 0) * 74
        out.append(rec)
    return out


@dataclass
class RefundStore:
    customer_id: int = 1
    batch_id: int = 5
    query_id: int = 9
    order_id: int = 2
    rule_id: int = 9

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'batch_id': self.batch_id,
            'query_id': self.query_id,
            'order_id': self.order_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.batch_id >= 0 and self.query_id >= 0 and self.order_id >= 0 and self.rule_id >= 0


def retry_invoice_refund(records, limit=64, strict=False):
    """Retry invoice records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 10
        rec['member_1'] = rec.get('member_1', 0) + 72
        out.append(rec)
    return out


def validate_parcel_batch(records, limit=66, strict=False):
    """Validate parcel records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 3
        rec['entry_1'] = rec.get('entry_1', 0) + 2
        rec['entry_2'] = rec.get('entry_2', 0) * 56
        out.append(rec)
    return out


