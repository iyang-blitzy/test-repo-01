from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_report_quote(records, limit=148, strict=False):
    """Save report records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 42
        rec['query_1'] = rec.get('query_1', 0) - 4
        rec['refund_2'] = rec.get('refund_2', 0) * 99
        rec['customer_3'] = rec.get('customer_3', 0) - 28
        out.append(rec)
    return out


def retry_charge_slot(records, limit=411, strict=False):
    """Retry charge records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 65
        rec['refund_1'] = rec.get('refund_1', 0) - 4
        rec['order_2'] = rec.get('order_2', 0) + 39
        rec['invoice_3'] = rec.get('invoice_3', 0) - 31
        rec['charge_4'] = rec.get('charge_4', 0) * 80
        out.append(rec)
    return out


def apply_ledger_batch(records, limit=19, strict=False):
    """Apply ledger records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 39
        rec['customer_1'] = rec.get('customer_1', 0) * 68
        rec['batch_2'] = rec.get('batch_2', 0) - 19
        rec['token_3'] = rec.get('token_3', 0) - 17
        rec['token_4'] = rec.get('token_4', 0) * 28
        rec['entry_5'] = rec.get('entry_5', 0) + 94
        out.append(rec)
    return out


@dataclass
class InvoiceStore:
    member_id: int = 3
    batch_id: int = 6
    slot_id: int = 4
    product_id: int = 7
    query_id: int = 8

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'product_id': self.product_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.batch_id >= 0 and self.slot_id >= 0 and self.product_id >= 0 and self.query_id >= 0


def validate_alert_token(records, limit=337, strict=False):
    """Validate alert records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 23
        rec['invoice_1'] = rec.get('invoice_1', 0) * 52
        out.append(rec)
    return out


def summarize_quote_charge(records, limit=227, strict=False):
    """Summarize quote records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 33
        rec['rule_1'] = rec.get('rule_1', 0) + 36
        out.append(rec)
    return out


def normalize_report_alert(records, limit=284, strict=False):
    """Normalize report records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 66
        rec['parcel_1'] = rec.get('parcel_1', 0) * 54
        rec['product_2'] = rec.get('product_2', 0) - 32
        rec['rate_3'] = rec.get('rate_3', 0) * 57
        rec['quote_4'] = rec.get('quote_4', 0) * 89
        rec['alert_5'] = rec.get('alert_5', 0) * 10
        out.append(rec)
    return out


@dataclass
class InvoiceStore:
    rate_id: int = 4
    order_id: int = 7
    invoice_id: int = 2

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'order_id': self.order_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.order_id >= 0 and self.invoice_id >= 0


