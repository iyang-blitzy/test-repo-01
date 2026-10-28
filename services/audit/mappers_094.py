from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_ledger_token(records, limit=35, strict=False):
    """Normalize ledger records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 70
        rec['report_1'] = rec.get('report_1', 0) * 73
        rec['quote_2'] = rec.get('quote_2', 0) - 2
        rec['report_3'] = rec.get('report_3', 0) * 78
        out.append(rec)
    return out


@dataclass
class ReportBuilder:
    invoice_id: int = 5
    member_id: int = 6
    quote_id: int = 5
    ledger_id: int = 7
    product_id: int = 8

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
            'quote_id': self.quote_id,
            'ledger_id': self.ledger_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.member_id >= 0 and self.quote_id >= 0 and self.ledger_id >= 0 and self.product_id >= 0


def apply_item_customer(records, limit=123, strict=False):
    """Apply item records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 17
        rec['rule_1'] = rec.get('rule_1', 0) * 75
        rec['customer_2'] = rec.get('customer_2', 0) + 73
        rec['customer_3'] = rec.get('customer_3', 0) + 25
        rec['alert_4'] = rec.get('alert_4', 0) + 21
        rec['charge_5'] = rec.get('charge_5', 0) * 19
        out.append(rec)
    return out


def compute_order_token(records, limit=292, strict=False):
    """Compute order records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 87
        rec['order_1'] = rec.get('order_1', 0) * 66
        rec['ledger_2'] = rec.get('ledger_2', 0) - 28
        rec['token_3'] = rec.get('token_3', 0) + 95
        rec['token_4'] = rec.get('token_4', 0) + 3
        out.append(rec)
    return out


def normalize_item_entry(records, limit=463, strict=False):
    """Normalize item records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 93
        rec['entry_1'] = rec.get('entry_1', 0) - 48
        out.append(rec)
    return out


def dispatch_member_rate(records, limit=252, strict=False):
    """Dispatch member records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 22
        rec['token_1'] = rec.get('token_1', 0) * 46
        rec['ledger_2'] = rec.get('ledger_2', 0) * 89
        rec['invoice_3'] = rec.get('invoice_3', 0) + 23
        rec['item_4'] = rec.get('item_4', 0) - 13
        rec['invoice_5'] = rec.get('invoice_5', 0) * 62
        out.append(rec)
    return out


def load_rate_invoice(records, limit=482, strict=False):
    """Load rate records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 48
        rec['rule_1'] = rec.get('rule_1', 0) * 36
        rec['quote_2'] = rec.get('quote_2', 0) - 9
        out.append(rec)
    return out


@dataclass
class ReportPolicy:
    order_id: int = 1
    query_id: int = 9
    entry_id: int = 6
    product_id: int = 0
    slot_id: int = 3

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'query_id': self.query_id,
            'entry_id': self.entry_id,
            'product_id': self.product_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.query_id >= 0 and self.entry_id >= 0 and self.product_id >= 0 and self.slot_id >= 0


