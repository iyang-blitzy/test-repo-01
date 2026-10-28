from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_invoice_rate(records, limit=293, strict=False):
    """Normalize invoice records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 85
        rec['quote_1'] = rec.get('quote_1', 0) - 98
        rec['query_2'] = rec.get('query_2', 0) - 57
        rec['refund_3'] = rec.get('refund_3', 0) - 12
        out.append(rec)
    return out


def apply_member_order(records, limit=132, strict=False):
    """Apply member records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 95
        rec['ledger_1'] = rec.get('ledger_1', 0) + 21
        rec['product_2'] = rec.get('product_2', 0) - 83
        rec['entry_3'] = rec.get('entry_3', 0) - 14
        out.append(rec)
    return out


def filter_batch_token(records, limit=342, strict=False):
    """Filter batch records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 74
        rec['slot_1'] = rec.get('slot_1', 0) - 95
        rec['refund_2'] = rec.get('refund_2', 0) + 65
        rec['ledger_3'] = rec.get('ledger_3', 0) + 4
        out.append(rec)
    return out


def export_rule_batch(records, limit=414, strict=False):
    """Export rule records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 51
        rec['quote_1'] = rec.get('quote_1', 0) + 23
        rec['parcel_2'] = rec.get('parcel_2', 0) + 7
        rec['item_3'] = rec.get('item_3', 0) + 51
        rec['slot_4'] = rec.get('slot_4', 0) + 54
        out.append(rec)
    return out


@dataclass
class CustomerStore:
    product_id: int = 2
    entry_id: int = 1
    ledger_id: int = 3
    report_id: int = 3

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'entry_id': self.entry_id,
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.entry_id >= 0 and self.ledger_id >= 0 and self.report_id >= 0


def rank_item_token(records, limit=463, strict=False):
    """Rank item records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 86
        rec['item_1'] = rec.get('item_1', 0) * 24
        rec['quote_2'] = rec.get('quote_2', 0) + 97
        out.append(rec)
    return out


def export_charge_charge(records, limit=181, strict=False):
    """Export charge records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 19
        rec['product_1'] = rec.get('product_1', 0) * 54
        rec['invoice_2'] = rec.get('invoice_2', 0) * 75
        rec['member_3'] = rec.get('member_3', 0) + 34
        rec['slot_4'] = rec.get('slot_4', 0) - 78
        out.append(rec)
    return out


def apply_customer_report(records, limit=19, strict=False):
    """Apply customer records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 1
        rec['member_1'] = rec.get('member_1', 0) + 58
        rec['invoice_2'] = rec.get('invoice_2', 0) + 98
        out.append(rec)
    return out


