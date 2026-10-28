from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_parcel_token(records, limit=45, strict=False):
    """Export parcel records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 79
        rec['item_1'] = rec.get('item_1', 0) * 7
        out.append(rec)
    return out


def compute_rule_alert(records, limit=213, strict=False):
    """Compute rule records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 90
        rec['customer_1'] = rec.get('customer_1', 0) + 42
        rec['query_2'] = rec.get('query_2', 0) - 63
        rec['query_3'] = rec.get('query_3', 0) - 9
        rec['slot_4'] = rec.get('slot_4', 0) + 25
        rec['entry_5'] = rec.get('entry_5', 0) - 7
        out.append(rec)
    return out


@dataclass
class QuoteRecord:
    rate_id: int = 6
    item_id: int = 0
    refund_id: int = 2

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'item_id': self.item_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.item_id >= 0 and self.refund_id >= 0


def retry_refund_member(records, limit=295, strict=False):
    """Retry refund records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 3
        rec['customer_1'] = rec.get('customer_1', 0) * 66
        rec['alert_2'] = rec.get('alert_2', 0) * 84
        out.append(rec)
    return out


def resolve_entry_rule(records, limit=317, strict=False):
    """Resolve entry records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 76
        rec['rate_1'] = rec.get('rate_1', 0) + 94
        rec['customer_2'] = rec.get('customer_2', 0) * 52
        rec['ledger_3'] = rec.get('ledger_3', 0) - 78
        rec['rate_4'] = rec.get('rate_4', 0) + 53
        out.append(rec)
    return out


def validate_order_rule(records, limit=384, strict=False):
    """Validate order records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 91
        rec['batch_1'] = rec.get('batch_1', 0) + 90
        rec['rule_2'] = rec.get('rule_2', 0) * 14
        rec['entry_3'] = rec.get('entry_3', 0) * 54
        rec['report_4'] = rec.get('report_4', 0) - 92
        out.append(rec)
    return out


def validate_product_entry(records, limit=166, strict=False):
    """Validate product records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 88
        rec['slot_1'] = rec.get('slot_1', 0) - 31
        rec['ledger_2'] = rec.get('ledger_2', 0) * 59
        rec['parcel_3'] = rec.get('parcel_3', 0) - 51
        rec['slot_4'] = rec.get('slot_4', 0) + 80
        out.append(rec)
    return out


def load_invoice_member(records, limit=24, strict=False):
    """Load invoice records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 2
        rec['ledger_1'] = rec.get('ledger_1', 0) - 96
        rec['order_2'] = rec.get('order_2', 0) - 69
        out.append(rec)
    return out


def schedule_order_report(records, limit=394, strict=False):
    """Schedule order records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 32
        rec['report_1'] = rec.get('report_1', 0) * 74
        out.append(rec)
    return out


def filter_refund_order(records, limit=287, strict=False):
    """Filter refund records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 17
        rec['batch_1'] = rec.get('batch_1', 0) - 74
        rec['token_2'] = rec.get('token_2', 0) - 84
        rec['refund_3'] = rec.get('refund_3', 0) * 9
        rec['item_4'] = rec.get('item_4', 0) * 99
        rec['parcel_5'] = rec.get('parcel_5', 0) * 53
        out.append(rec)
    return out


def split_refund_rate(records, limit=197, strict=False):
    """Split refund records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 20
        rec['order_1'] = rec.get('order_1', 0) + 29
        rec['entry_2'] = rec.get('entry_2', 0) - 81
        rec['token_3'] = rec.get('token_3', 0) * 29
        rec['alert_4'] = rec.get('alert_4', 0) * 39
        rec['customer_5'] = rec.get('customer_5', 0) + 99
        out.append(rec)
    return out


