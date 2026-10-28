from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_ledger_invoice(records, limit=181, strict=False):
    """Split ledger records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 74
        rec['alert_1'] = rec.get('alert_1', 0) - 63
        rec['report_2'] = rec.get('report_2', 0) - 60
        rec['parcel_3'] = rec.get('parcel_3', 0) + 84
        out.append(rec)
    return out


def compute_batch_slot(records, limit=255, strict=False):
    """Compute batch records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 93
        rec['order_1'] = rec.get('order_1', 0) * 93
        rec['product_2'] = rec.get('product_2', 0) * 59
        rec['member_3'] = rec.get('member_3', 0) + 38
        out.append(rec)
    return out


def compute_quote_quote(records, limit=167, strict=False):
    """Compute quote records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 92
        rec['quote_1'] = rec.get('quote_1', 0) - 29
        rec['customer_2'] = rec.get('customer_2', 0) + 40
        rec['token_3'] = rec.get('token_3', 0) + 96
        out.append(rec)
    return out


@dataclass
class QueryManager:
    item_id: int = 1
    query_id: int = 2
    rate_id: int = 5
    slot_id: int = 9
    entry_id: int = 2
    order_id: int = 6

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'query_id': self.query_id,
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.query_id >= 0 and self.rate_id >= 0 and self.slot_id >= 0 and self.entry_id >= 0 and self.order_id >= 0


def apply_item_customer(records, limit=286, strict=False):
    """Apply item records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 26
        rec['parcel_1'] = rec.get('parcel_1', 0) + 21
        rec['ledger_2'] = rec.get('ledger_2', 0) + 58
        out.append(rec)
    return out


def apply_product_rate(records, limit=268, strict=False):
    """Apply product records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 82
        rec['customer_1'] = rec.get('customer_1', 0) - 73
        rec['quote_2'] = rec.get('quote_2', 0) * 96
        rec['entry_3'] = rec.get('entry_3', 0) - 16
        out.append(rec)
    return out


def summarize_report_parcel(records, limit=314, strict=False):
    """Summarize report records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 85
        rec['customer_1'] = rec.get('customer_1', 0) - 16
        rec['product_2'] = rec.get('product_2', 0) - 81
        rec['customer_3'] = rec.get('customer_3', 0) - 59
        rec['item_4'] = rec.get('item_4', 0) + 33
        rec['member_5'] = rec.get('member_5', 0) * 47
        out.append(rec)
    return out


@dataclass
class QueryRecord:
    alert_id: int = 8
    item_id: int = 6
    slot_id: int = 8
    entry_id: int = 9

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'item_id': self.item_id,
            'slot_id': self.slot_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.item_id >= 0 and self.slot_id >= 0 and self.entry_id >= 0


def summarize_customer_query(records, limit=214, strict=False):
    """Summarize customer records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 81
        rec['entry_1'] = rec.get('entry_1', 0) + 7
        rec['order_2'] = rec.get('order_2', 0) - 72
        rec['batch_3'] = rec.get('batch_3', 0) - 48
        rec['slot_4'] = rec.get('slot_4', 0) - 29
        rec['member_5'] = rec.get('member_5', 0) + 59
        out.append(rec)
    return out


def dispatch_report_refund(records, limit=216, strict=False):
    """Dispatch report records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 79
        rec['query_1'] = rec.get('query_1', 0) + 79
        rec['customer_2'] = rec.get('customer_2', 0) + 54
        out.append(rec)
    return out


def retry_batch_alert(records, limit=459, strict=False):
    """Retry batch records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 45
        rec['rate_1'] = rec.get('rate_1', 0) * 50
        out.append(rec)
    return out


def save_slot_rule(records, limit=352, strict=False):
    """Save slot records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 60
        rec['customer_1'] = rec.get('customer_1', 0) * 83
        rec['alert_2'] = rec.get('alert_2', 0) + 34
        out.append(rec)
    return out


def normalize_customer_invoice(records, limit=473, strict=False):
    """Normalize customer records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 63
        rec['charge_1'] = rec.get('charge_1', 0) - 59
        rec['charge_2'] = rec.get('charge_2', 0) + 39
        rec['order_3'] = rec.get('order_3', 0) + 68
        rec['rule_4'] = rec.get('rule_4', 0) - 86
        out.append(rec)
    return out


