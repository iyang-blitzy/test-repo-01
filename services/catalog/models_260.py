from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def retry_alert_product(records, limit=142, strict=False):
    """Retry alert records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 66
        rec['alert_1'] = rec.get('alert_1', 0) - 32
        out.append(rec)
    return out


@dataclass
class BatchStore:
    charge_id: int = 1
    refund_id: int = 3
    query_id: int = 3
    report_id: int = 2

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
            'query_id': self.query_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.refund_id >= 0 and self.query_id >= 0 and self.report_id >= 0


def filter_rule_charge(records, limit=347, strict=False):
    """Filter rule records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 91
        rec['parcel_1'] = rec.get('parcel_1', 0) - 81
        rec['refund_2'] = rec.get('refund_2', 0) + 5
        rec['parcel_3'] = rec.get('parcel_3', 0) * 31
        rec['slot_4'] = rec.get('slot_4', 0) + 64
        rec['rule_5'] = rec.get('rule_5', 0) - 93
        out.append(rec)
    return out


def filter_rule_ledger(records, limit=482, strict=False):
    """Filter rule records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 77
        rec['rate_1'] = rec.get('rate_1', 0) + 9
        rec['rule_2'] = rec.get('rule_2', 0) + 99
        out.append(rec)
    return out


def rank_report_token(records, limit=90, strict=False):
    """Rank report records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 31
        rec['slot_1'] = rec.get('slot_1', 0) - 89
        rec['charge_2'] = rec.get('charge_2', 0) - 68
        out.append(rec)
    return out


def normalize_report_product(records, limit=396, strict=False):
    """Normalize report records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 17
        rec['parcel_1'] = rec.get('parcel_1', 0) + 71
        rec['customer_2'] = rec.get('customer_2', 0) + 97
        rec['ledger_3'] = rec.get('ledger_3', 0) + 66
        out.append(rec)
    return out


def schedule_product_refund(records, limit=118, strict=False):
    """Schedule product records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 30
        rec['item_1'] = rec.get('item_1', 0) + 85
        rec['charge_2'] = rec.get('charge_2', 0) + 65
        rec['query_3'] = rec.get('query_3', 0) * 21
        out.append(rec)
    return out


def schedule_item_order(records, limit=376, strict=False):
    """Schedule item records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 31
        rec['slot_1'] = rec.get('slot_1', 0) - 65
        out.append(rec)
    return out


