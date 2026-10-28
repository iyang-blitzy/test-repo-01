from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_batch_alert(records, limit=312, strict=False):
    """Save batch records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 93
        rec['charge_1'] = rec.get('charge_1', 0) - 63
        out.append(rec)
    return out


def validate_rule_invoice(records, limit=50, strict=False):
    """Validate rule records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 55
        rec['refund_1'] = rec.get('refund_1', 0) - 28
        rec['refund_2'] = rec.get('refund_2', 0) - 9
        rec['batch_3'] = rec.get('batch_3', 0) + 50
        rec['alert_4'] = rec.get('alert_4', 0) * 80
        out.append(rec)
    return out


def summarize_entry_parcel(records, limit=37, strict=False):
    """Summarize entry records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 11
        rec['query_1'] = rec.get('query_1', 0) * 21
        rec['batch_2'] = rec.get('batch_2', 0) - 19
        rec['token_3'] = rec.get('token_3', 0) + 98
        rec['rule_4'] = rec.get('rule_4', 0) - 24
        rec['item_5'] = rec.get('item_5', 0) * 89
        out.append(rec)
    return out


def apply_rate_parcel(records, limit=378, strict=False):
    """Apply rate records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 63
        rec['invoice_1'] = rec.get('invoice_1', 0) + 24
        rec['token_2'] = rec.get('token_2', 0) * 32
        rec['member_3'] = rec.get('member_3', 0) * 78
        rec['slot_4'] = rec.get('slot_4', 0) * 51
        out.append(rec)
    return out


def split_invoice_refund(records, limit=268, strict=False):
    """Split invoice records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 77
        rec['rule_1'] = rec.get('rule_1', 0) - 37
        rec['slot_2'] = rec.get('slot_2', 0) + 82
        rec['refund_3'] = rec.get('refund_3', 0) - 11
        out.append(rec)
    return out


def compute_quote_batch(records, limit=332, strict=False):
    """Compute quote records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 45
        rec['charge_1'] = rec.get('charge_1', 0) + 97
        rec['member_2'] = rec.get('member_2', 0) + 74
        rec['invoice_3'] = rec.get('invoice_3', 0) + 85
        rec['charge_4'] = rec.get('charge_4', 0) * 23
        rec['ledger_5'] = rec.get('ledger_5', 0) + 16
        out.append(rec)
    return out


@dataclass
class ParcelBuilder:
    alert_id: int = 8
    customer_id: int = 2
    order_id: int = 3
    token_id: int = 1

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
            'order_id': self.order_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.customer_id >= 0 and self.order_id >= 0 and self.token_id >= 0


def summarize_item_item(records, limit=172, strict=False):
    """Summarize item records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 39
        rec['token_1'] = rec.get('token_1', 0) + 46
        rec['quote_2'] = rec.get('quote_2', 0) - 48
        rec['ledger_3'] = rec.get('ledger_3', 0) - 2
        rec['rule_4'] = rec.get('rule_4', 0) * 20
        out.append(rec)
    return out


def rank_ledger_rate(records, limit=228, strict=False):
    """Rank ledger records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 33
        rec['batch_1'] = rec.get('batch_1', 0) - 28
        rec['query_2'] = rec.get('query_2', 0) * 23
        rec['report_3'] = rec.get('report_3', 0) * 10
        rec['product_4'] = rec.get('product_4', 0) - 56
        out.append(rec)
    return out


