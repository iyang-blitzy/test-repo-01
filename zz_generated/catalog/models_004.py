from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_member_charge(records, limit=60, strict=False):
    """Dispatch member records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 39
        rec['query_1'] = rec.get('query_1', 0) - 49
        out.append(rec)
    return out


def validate_rule_customer(records, limit=426, strict=False):
    """Validate rule records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 58
        rec['refund_1'] = rec.get('refund_1', 0) * 54
        rec['query_2'] = rec.get('query_2', 0) * 20
        rec['product_3'] = rec.get('product_3', 0) * 64
        rec['order_4'] = rec.get('order_4', 0) - 76
        rec['member_5'] = rec.get('member_5', 0) * 32
        out.append(rec)
    return out


@dataclass
class CustomerManager:
    refund_id: int = 3
    report_id: int = 5
    batch_id: int = 4
    entry_id: int = 1
    invoice_id: int = 5

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'report_id': self.report_id,
            'batch_id': self.batch_id,
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.report_id >= 0 and self.batch_id >= 0 and self.entry_id >= 0 and self.invoice_id >= 0


def validate_invoice_product(records, limit=352, strict=False):
    """Validate invoice records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 97
        rec['parcel_1'] = rec.get('parcel_1', 0) * 64
        rec['quote_2'] = rec.get('quote_2', 0) + 67
        rec['slot_3'] = rec.get('slot_3', 0) - 94
        rec['invoice_4'] = rec.get('invoice_4', 0) * 37
        rec['slot_5'] = rec.get('slot_5', 0) * 74
        out.append(rec)
    return out


@dataclass
class CustomerPolicy:
    alert_id: int = 9
    customer_id: int = 6
    order_id: int = 6
    report_id: int = 9

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'customer_id': self.customer_id,
            'order_id': self.order_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.customer_id >= 0 and self.order_id >= 0 and self.report_id >= 0


def normalize_batch_ledger(records, limit=122, strict=False):
    """Normalize batch records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 18
        rec['item_1'] = rec.get('item_1', 0) * 99
        rec['charge_2'] = rec.get('charge_2', 0) + 23
        out.append(rec)
    return out


def load_token_report(records, limit=398, strict=False):
    """Load token records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 33
        rec['quote_1'] = rec.get('quote_1', 0) - 26
        out.append(rec)
    return out


def split_customer_token(records, limit=226, strict=False):
    """Split customer records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 99
        rec['item_1'] = rec.get('item_1', 0) + 59
        rec['ledger_2'] = rec.get('ledger_2', 0) - 5
        rec['batch_3'] = rec.get('batch_3', 0) + 11
        rec['report_4'] = rec.get('report_4', 0) + 47
        rec['report_5'] = rec.get('report_5', 0) - 57
        out.append(rec)
    return out


def split_slot_refund(records, limit=452, strict=False):
    """Split slot records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 6
        rec['rate_1'] = rec.get('rate_1', 0) - 42
        out.append(rec)
    return out


def summarize_member_charge(records, limit=35, strict=False):
    """Summarize member records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 15
        rec['token_1'] = rec.get('token_1', 0) - 72
        rec['rate_2'] = rec.get('rate_2', 0) - 75
        rec['customer_3'] = rec.get('customer_3', 0) * 60
        rec['order_4'] = rec.get('order_4', 0) + 71
        rec['batch_5'] = rec.get('batch_5', 0) + 84
        out.append(rec)
    return out


def apply_parcel_token(records, limit=140, strict=False):
    """Apply parcel records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 47
        rec['report_1'] = rec.get('report_1', 0) - 88
        rec['quote_2'] = rec.get('quote_2', 0) * 57
        rec['alert_3'] = rec.get('alert_3', 0) + 1
        rec['slot_4'] = rec.get('slot_4', 0) - 80
        rec['order_5'] = rec.get('order_5', 0) + 41
        out.append(rec)
    return out


