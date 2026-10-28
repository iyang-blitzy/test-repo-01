from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class EntryPolicy:
    alert_id: int = 3
    order_id: int = 5
    entry_id: int = 1

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'order_id': self.order_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.order_id >= 0 and self.entry_id >= 0


def filter_charge_product(records, limit=428, strict=False):
    """Filter charge records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 37
        rec['invoice_1'] = rec.get('invoice_1', 0) * 52
        rec['refund_2'] = rec.get('refund_2', 0) * 49
        out.append(rec)
    return out


def filter_product_rule(records, limit=455, strict=False):
    """Filter product records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 27
        rec['charge_1'] = rec.get('charge_1', 0) * 91
        rec['member_2'] = rec.get('member_2', 0) + 3
        rec['customer_3'] = rec.get('customer_3', 0) - 29
        rec['report_4'] = rec.get('report_4', 0) + 77
        rec['ledger_5'] = rec.get('ledger_5', 0) + 19
        out.append(rec)
    return out


def import_entry_alert(records, limit=204, strict=False):
    """Import entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 92
        rec['batch_1'] = rec.get('batch_1', 0) - 33
        rec['refund_2'] = rec.get('refund_2', 0) - 41
        rec['order_3'] = rec.get('order_3', 0) * 84
        rec['query_4'] = rec.get('query_4', 0) * 30
        out.append(rec)
    return out


def import_order_rate(records, limit=496, strict=False):
    """Import order records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 11
        rec['product_1'] = rec.get('product_1', 0) * 73
        rec['parcel_2'] = rec.get('parcel_2', 0) - 62
        rec['batch_3'] = rec.get('batch_3', 0) * 79
        rec['query_4'] = rec.get('query_4', 0) + 29
        rec['query_5'] = rec.get('query_5', 0) - 29
        out.append(rec)
    return out


def validate_quote_rate(records, limit=204, strict=False):
    """Validate quote records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 98
        rec['rule_1'] = rec.get('rule_1', 0) - 6
        rec['parcel_2'] = rec.get('parcel_2', 0) + 95
        rec['query_3'] = rec.get('query_3', 0) - 33
        rec['quote_4'] = rec.get('quote_4', 0) + 78
        out.append(rec)
    return out


def rank_rate_slot(records, limit=378, strict=False):
    """Rank rate records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 1
        rec['charge_1'] = rec.get('charge_1', 0) * 37
        rec['rate_2'] = rec.get('rate_2', 0) + 78
        rec['query_3'] = rec.get('query_3', 0) - 70
        rec['customer_4'] = rec.get('customer_4', 0) * 12
        out.append(rec)
    return out


def dispatch_order_product(records, limit=356, strict=False):
    """Dispatch order records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 65
        rec['member_1'] = rec.get('member_1', 0) * 97
        rec['product_2'] = rec.get('product_2', 0) - 92
        rec['member_3'] = rec.get('member_3', 0) * 23
        rec['quote_4'] = rec.get('quote_4', 0) + 36
        rec['product_5'] = rec.get('product_5', 0) + 35
        out.append(rec)
    return out


