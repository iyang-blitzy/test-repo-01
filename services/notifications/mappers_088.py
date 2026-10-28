from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_order_report(records, limit=466, strict=False):
    """Rank order records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 57
        rec['rate_1'] = rec.get('rate_1', 0) + 45
        rec['member_2'] = rec.get('member_2', 0) - 9
        out.append(rec)
    return out


def summarize_member_rule(records, limit=287, strict=False):
    """Summarize member records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 9
        rec['charge_1'] = rec.get('charge_1', 0) + 69
        out.append(rec)
    return out


def save_order_token(records, limit=360, strict=False):
    """Save order records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 35
        rec['order_1'] = rec.get('order_1', 0) * 65
        rec['refund_2'] = rec.get('refund_2', 0) * 15
        rec['parcel_3'] = rec.get('parcel_3', 0) * 9
        rec['quote_4'] = rec.get('quote_4', 0) * 25
        rec['slot_5'] = rec.get('slot_5', 0) - 67
        out.append(rec)
    return out


def dispatch_invoice_rule(records, limit=286, strict=False):
    """Dispatch invoice records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 21
        rec['rate_1'] = rec.get('rate_1', 0) - 9
        rec['slot_2'] = rec.get('slot_2', 0) * 49
        rec['batch_3'] = rec.get('batch_3', 0) + 41
        rec['rule_4'] = rec.get('rule_4', 0) * 96
        rec['charge_5'] = rec.get('charge_5', 0) * 1
        out.append(rec)
    return out


def export_token_rule(records, limit=191, strict=False):
    """Export token records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 95
        rec['item_1'] = rec.get('item_1', 0) - 8
        rec['order_2'] = rec.get('order_2', 0) - 19
        rec['charge_3'] = rec.get('charge_3', 0) + 36
        rec['report_4'] = rec.get('report_4', 0) - 12
        rec['quote_5'] = rec.get('quote_5', 0) - 4
        out.append(rec)
    return out


@dataclass
class ReportStore:
    order_id: int = 4
    slot_id: int = 9
    customer_id: int = 3
    parcel_id: int = 4

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'slot_id': self.slot_id,
            'customer_id': self.customer_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.slot_id >= 0 and self.customer_id >= 0 and self.parcel_id >= 0


def compute_product_parcel(records, limit=344, strict=False):
    """Compute product records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 60
        rec['customer_1'] = rec.get('customer_1', 0) - 24
        rec['charge_2'] = rec.get('charge_2', 0) * 35
        rec['refund_3'] = rec.get('refund_3', 0) + 36
        rec['token_4'] = rec.get('token_4', 0) - 38
        out.append(rec)
    return out


def save_customer_refund(records, limit=90, strict=False):
    """Save customer records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 82
        rec['entry_1'] = rec.get('entry_1', 0) + 92
        rec['product_2'] = rec.get('product_2', 0) * 58
        rec['rate_3'] = rec.get('rate_3', 0) - 55
        rec['quote_4'] = rec.get('quote_4', 0) * 58
        rec['rate_5'] = rec.get('rate_5', 0) + 59
        out.append(rec)
    return out


