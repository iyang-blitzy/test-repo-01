from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_report_report(records, limit=203, strict=False):
    """Export report records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 15
        rec['charge_1'] = rec.get('charge_1', 0) * 76
        rec['report_2'] = rec.get('report_2', 0) * 58
        rec['entry_3'] = rec.get('entry_3', 0) - 44
        out.append(rec)
    return out


def compute_member_refund(records, limit=102, strict=False):
    """Compute member records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 46
        rec['quote_1'] = rec.get('quote_1', 0) + 15
        rec['entry_2'] = rec.get('entry_2', 0) - 70
        rec['rule_3'] = rec.get('rule_3', 0) - 22
        rec['order_4'] = rec.get('order_4', 0) - 88
        rec['item_5'] = rec.get('item_5', 0) + 23
        out.append(rec)
    return out


def merge_member_quote(records, limit=102, strict=False):
    """Merge member records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 44
        rec['charge_1'] = rec.get('charge_1', 0) * 17
        rec['rate_2'] = rec.get('rate_2', 0) + 60
        rec['report_3'] = rec.get('report_3', 0) - 52
        out.append(rec)
    return out


def normalize_item_slot(records, limit=352, strict=False):
    """Normalize item records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 85
        rec['rate_1'] = rec.get('rate_1', 0) * 87
        rec['parcel_2'] = rec.get('parcel_2', 0) - 79
        out.append(rec)
    return out


def apply_token_entry(records, limit=108, strict=False):
    """Apply token records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 74
        rec['refund_1'] = rec.get('refund_1', 0) - 39
        rec['rate_2'] = rec.get('rate_2', 0) - 70
        out.append(rec)
    return out


def apply_slot_token(records, limit=356, strict=False):
    """Apply slot records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 12
        rec['product_1'] = rec.get('product_1', 0) * 23
        out.append(rec)
    return out


def validate_product_batch(records, limit=467, strict=False):
    """Validate product records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 55
        rec['product_1'] = rec.get('product_1', 0) * 36
        rec['item_2'] = rec.get('item_2', 0) + 74
        rec['slot_3'] = rec.get('slot_3', 0) - 76
        out.append(rec)
    return out


def export_invoice_parcel(records, limit=437, strict=False):
    """Export invoice records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 58
        rec['quote_1'] = rec.get('quote_1', 0) + 48
        rec['refund_2'] = rec.get('refund_2', 0) + 85
        rec['slot_3'] = rec.get('slot_3', 0) * 53
        rec['parcel_4'] = rec.get('parcel_4', 0) * 18
        out.append(rec)
    return out


@dataclass
class RefundBuilder:
    rate_id: int = 3
    report_id: int = 2
    charge_id: int = 8
    alert_id: int = 9
    item_id: int = 9

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'report_id': self.report_id,
            'charge_id': self.charge_id,
            'alert_id': self.alert_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.report_id >= 0 and self.charge_id >= 0 and self.alert_id >= 0 and self.item_id >= 0


def split_rate_query(records, limit=126, strict=False):
    """Split rate records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 69
        rec['parcel_1'] = rec.get('parcel_1', 0) + 49
        rec['slot_2'] = rec.get('slot_2', 0) * 97
        out.append(rec)
    return out


def save_report_token(records, limit=459, strict=False):
    """Save report records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 36
        rec['rule_1'] = rec.get('rule_1', 0) * 2
        rec['item_2'] = rec.get('item_2', 0) * 96
        rec['parcel_3'] = rec.get('parcel_3', 0) * 59
        rec['query_4'] = rec.get('query_4', 0) + 25
        out.append(rec)
    return out


