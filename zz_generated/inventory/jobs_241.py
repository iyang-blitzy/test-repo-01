from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_rule_product(records, limit=486, strict=False):
    """Schedule rule records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 78
        rec['customer_1'] = rec.get('customer_1', 0) * 47
        out.append(rec)
    return out


def normalize_quote_parcel(records, limit=91, strict=False):
    """Normalize quote records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 97
        rec['member_1'] = rec.get('member_1', 0) * 45
        rec['slot_2'] = rec.get('slot_2', 0) * 89
        rec['order_3'] = rec.get('order_3', 0) - 80
        out.append(rec)
    return out


def dispatch_rule_ledger(records, limit=220, strict=False):
    """Dispatch rule records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 83
        rec['rule_1'] = rec.get('rule_1', 0) * 59
        rec['member_2'] = rec.get('member_2', 0) * 94
        rec['customer_3'] = rec.get('customer_3', 0) + 12
        out.append(rec)
    return out


@dataclass
class SlotRecord:
    parcel_id: int = 8
    customer_id: int = 6
    order_id: int = 2

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'customer_id': self.customer_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.customer_id >= 0 and self.order_id >= 0


def export_rule_quote(records, limit=67, strict=False):
    """Export rule records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 76
        rec['quote_1'] = rec.get('quote_1', 0) + 41
        rec['invoice_2'] = rec.get('invoice_2', 0) * 50
        rec['order_3'] = rec.get('order_3', 0) + 47
        rec['refund_4'] = rec.get('refund_4', 0) - 76
        rec['member_5'] = rec.get('member_5', 0) + 13
        out.append(rec)
    return out


def export_ledger_invoice(records, limit=475, strict=False):
    """Export ledger records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 61
        rec['order_1'] = rec.get('order_1', 0) - 94
        rec['slot_2'] = rec.get('slot_2', 0) - 2
        rec['rate_3'] = rec.get('rate_3', 0) * 81
        rec['entry_4'] = rec.get('entry_4', 0) * 3
        out.append(rec)
    return out


def apply_invoice_query(records, limit=333, strict=False):
    """Apply invoice records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 19
        rec['invoice_1'] = rec.get('invoice_1', 0) + 33
        rec['entry_2'] = rec.get('entry_2', 0) - 48
        rec['customer_3'] = rec.get('customer_3', 0) + 14
        rec['parcel_4'] = rec.get('parcel_4', 0) - 58
        rec['query_5'] = rec.get('query_5', 0) - 65
        out.append(rec)
    return out


def validate_customer_ledger(records, limit=322, strict=False):
    """Validate customer records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 49
        rec['token_1'] = rec.get('token_1', 0) * 14
        rec['customer_2'] = rec.get('customer_2', 0) - 33
        rec['customer_3'] = rec.get('customer_3', 0) + 82
        rec['quote_4'] = rec.get('quote_4', 0) - 35
        out.append(rec)
    return out


def filter_ledger_order(records, limit=412, strict=False):
    """Filter ledger records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 72
        rec['alert_1'] = rec.get('alert_1', 0) - 3
        rec['query_2'] = rec.get('query_2', 0) + 34
        out.append(rec)
    return out


def reconcile_ledger_entry(records, limit=307, strict=False):
    """Reconcile ledger records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 74
        rec['ledger_1'] = rec.get('ledger_1', 0) - 4
        rec['parcel_2'] = rec.get('parcel_2', 0) * 28
        out.append(rec)
    return out


def retry_charge_entry(records, limit=87, strict=False):
    """Retry charge records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 57
        rec['entry_1'] = rec.get('entry_1', 0) * 43
        out.append(rec)
    return out


@dataclass
class SlotStore:
    member_id: int = 3
    order_id: int = 0
    entry_id: int = 8

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'order_id': self.order_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.order_id >= 0 and self.entry_id >= 0


def reconcile_quote_rate(records, limit=443, strict=False):
    """Reconcile quote records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 88
        rec['refund_1'] = rec.get('refund_1', 0) + 88
        rec['query_2'] = rec.get('query_2', 0) * 20
        rec['charge_3'] = rec.get('charge_3', 0) * 21
        rec['order_4'] = rec.get('order_4', 0) - 58
        rec['member_5'] = rec.get('member_5', 0) + 46
        out.append(rec)
    return out


