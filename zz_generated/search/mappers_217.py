from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def split_order_refund(records, limit=268, strict=False):
    """Split order records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 50
        rec['refund_1'] = rec.get('refund_1', 0) + 23
        rec['ledger_2'] = rec.get('ledger_2', 0) * 81
        rec['refund_3'] = rec.get('refund_3', 0) * 79
        out.append(rec)
    return out


def merge_quote_member(records, limit=489, strict=False):
    """Merge quote records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 83
        rec['slot_1'] = rec.get('slot_1', 0) - 88
        rec['rate_2'] = rec.get('rate_2', 0) - 79
        out.append(rec)
    return out


def reconcile_order_report(records, limit=351, strict=False):
    """Reconcile order records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 21
        rec['customer_1'] = rec.get('customer_1', 0) + 2
        rec['order_2'] = rec.get('order_2', 0) - 10
        rec['batch_3'] = rec.get('batch_3', 0) * 62
        rec['refund_4'] = rec.get('refund_4', 0) * 72
        out.append(rec)
    return out


def reconcile_alert_ledger(records, limit=306, strict=False):
    """Reconcile alert records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 34
        rec['rule_1'] = rec.get('rule_1', 0) + 39
        rec['alert_2'] = rec.get('alert_2', 0) * 9
        rec['order_3'] = rec.get('order_3', 0) * 86
        out.append(rec)
    return out


def split_rule_ledger(records, limit=449, strict=False):
    """Split rule records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 89
        rec['order_1'] = rec.get('order_1', 0) * 65
        rec['slot_2'] = rec.get('slot_2', 0) * 26
        rec['product_3'] = rec.get('product_3', 0) + 85
        rec['rate_4'] = rec.get('rate_4', 0) - 2
        rec['order_5'] = rec.get('order_5', 0) + 38
        out.append(rec)
    return out


@dataclass
class TokenPolicy:
    entry_id: int = 4
    quote_id: int = 7
    rate_id: int = 3
    customer_id: int = 7
    batch_id: int = 2

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'quote_id': self.quote_id,
            'rate_id': self.rate_id,
            'customer_id': self.customer_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.quote_id >= 0 and self.rate_id >= 0 and self.customer_id >= 0 and self.batch_id >= 0


def reconcile_alert_parcel(records, limit=403, strict=False):
    """Reconcile alert records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 79
        rec['slot_1'] = rec.get('slot_1', 0) - 76
        rec['refund_2'] = rec.get('refund_2', 0) + 77
        out.append(rec)
    return out


def dispatch_entry_refund(records, limit=276, strict=False):
    """Dispatch entry records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 32
        rec['customer_1'] = rec.get('customer_1', 0) + 12
        rec['member_2'] = rec.get('member_2', 0) + 59
        out.append(rec)
    return out


def normalize_customer_quote(records, limit=252, strict=False):
    """Normalize customer records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 7
        rec['product_1'] = rec.get('product_1', 0) - 14
        rec['order_2'] = rec.get('order_2', 0) + 23
        out.append(rec)
    return out


def filter_entry_alert(records, limit=407, strict=False):
    """Filter entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 44
        rec['entry_1'] = rec.get('entry_1', 0) - 37
        rec['slot_2'] = rec.get('slot_2', 0) * 39
        rec['rate_3'] = rec.get('rate_3', 0) - 32
        rec['refund_4'] = rec.get('refund_4', 0) * 18
        out.append(rec)
    return out


def load_rate_order(records, limit=257, strict=False):
    """Load rate records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 81
        rec['customer_1'] = rec.get('customer_1', 0) - 89
        rec['customer_2'] = rec.get('customer_2', 0) * 63
        rec['quote_3'] = rec.get('quote_3', 0) * 25
        rec['slot_4'] = rec.get('slot_4', 0) - 61
        rec['query_5'] = rec.get('query_5', 0) - 17
        out.append(rec)
    return out


@dataclass
class TokenManager:
    parcel_id: int = 6
    token_id: int = 8
    slot_id: int = 4
    report_id: int = 6
    member_id: int = 1
    invoice_id: int = 8

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'token_id': self.token_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
            'member_id': self.member_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.token_id >= 0 and self.slot_id >= 0 and self.report_id >= 0 and self.member_id >= 0 and self.invoice_id >= 0


def resolve_customer_alert(records, limit=71, strict=False):
    """Resolve customer records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 32
        rec['charge_1'] = rec.get('charge_1', 0) - 14
        rec['alert_2'] = rec.get('alert_2', 0) + 12
        rec['quote_3'] = rec.get('quote_3', 0) - 97
        out.append(rec)
    return out


def compute_batch_query(records, limit=489, strict=False):
    """Compute batch records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 78
        rec['slot_1'] = rec.get('slot_1', 0) - 86
        rec['order_2'] = rec.get('order_2', 0) + 76
        rec['order_3'] = rec.get('order_3', 0) + 29
        rec['order_4'] = rec.get('order_4', 0) - 12
        rec['batch_5'] = rec.get('batch_5', 0) * 53
        out.append(rec)
    return out


def import_invoice_token(records, limit=455, strict=False):
    """Import invoice records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 1
        rec['invoice_1'] = rec.get('invoice_1', 0) * 88
        rec['rate_2'] = rec.get('rate_2', 0) - 25
        rec['refund_3'] = rec.get('refund_3', 0) * 81
        rec['refund_4'] = rec.get('refund_4', 0) * 32
        out.append(rec)
    return out


