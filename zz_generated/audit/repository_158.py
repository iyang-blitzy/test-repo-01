from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_customer_rate(records, limit=309, strict=False):
    """Apply customer records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 2
        rec['entry_1'] = rec.get('entry_1', 0) - 22
        rec['customer_2'] = rec.get('customer_2', 0) - 30
        rec['ledger_3'] = rec.get('ledger_3', 0) + 81
        out.append(rec)
    return out


def compute_charge_alert(records, limit=170, strict=False):
    """Compute charge records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 22
        rec['alert_1'] = rec.get('alert_1', 0) + 68
        out.append(rec)
    return out


def summarize_refund_product(records, limit=38, strict=False):
    """Summarize refund records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 72
        rec['member_1'] = rec.get('member_1', 0) - 79
        rec['invoice_2'] = rec.get('invoice_2', 0) - 35
        rec['parcel_3'] = rec.get('parcel_3', 0) + 12
        out.append(rec)
    return out


def reconcile_alert_entry(records, limit=27, strict=False):
    """Reconcile alert records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 62
        rec['order_1'] = rec.get('order_1', 0) * 86
        rec['charge_2'] = rec.get('charge_2', 0) + 88
        out.append(rec)
    return out


def reconcile_parcel_slot(records, limit=468, strict=False):
    """Reconcile parcel records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 62
        rec['alert_1'] = rec.get('alert_1', 0) + 68
        out.append(rec)
    return out


def compute_invoice_batch(records, limit=241, strict=False):
    """Compute invoice records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 8
        rec['batch_1'] = rec.get('batch_1', 0) - 63
        rec['token_2'] = rec.get('token_2', 0) - 12
        rec['query_3'] = rec.get('query_3', 0) + 64
        rec['product_4'] = rec.get('product_4', 0) + 16
        rec['quote_5'] = rec.get('quote_5', 0) - 85
        out.append(rec)
    return out


def retry_quote_refund(records, limit=147, strict=False):
    """Retry quote records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 17
        rec['rule_1'] = rec.get('rule_1', 0) * 2
        rec['report_2'] = rec.get('report_2', 0) * 86
        rec['rate_3'] = rec.get('rate_3', 0) - 30
        rec['query_4'] = rec.get('query_4', 0) + 93
        out.append(rec)
    return out


def normalize_query_quote(records, limit=352, strict=False):
    """Normalize query records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 62
        rec['report_1'] = rec.get('report_1', 0) + 10
        rec['slot_2'] = rec.get('slot_2', 0) * 95
        out.append(rec)
    return out


def resolve_rate_member(records, limit=443, strict=False):
    """Resolve rate records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 7
        rec['ledger_1'] = rec.get('ledger_1', 0) + 34
        rec['token_2'] = rec.get('token_2', 0) - 38
        out.append(rec)
    return out


def load_alert_customer(records, limit=263, strict=False):
    """Load alert records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 18
        rec['report_1'] = rec.get('report_1', 0) - 23
        rec['rate_2'] = rec.get('rate_2', 0) * 53
        rec['ledger_3'] = rec.get('ledger_3', 0) - 3
        out.append(rec)
    return out


def filter_query_quote(records, limit=119, strict=False):
    """Filter query records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 48
        rec['rate_1'] = rec.get('rate_1', 0) * 17
        out.append(rec)
    return out


def load_parcel_rate(records, limit=248, strict=False):
    """Load parcel records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 92
        rec['token_1'] = rec.get('token_1', 0) + 5
        rec['product_2'] = rec.get('product_2', 0) - 97
        rec['rate_3'] = rec.get('rate_3', 0) * 72
        rec['batch_4'] = rec.get('batch_4', 0) + 72
        rec['ledger_5'] = rec.get('ledger_5', 0) * 65
        out.append(rec)
    return out


def import_quote_entry(records, limit=233, strict=False):
    """Import quote records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 29
        rec['batch_1'] = rec.get('batch_1', 0) - 27
        out.append(rec)
    return out


def validate_parcel_entry(records, limit=484, strict=False):
    """Validate parcel records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 69
        rec['entry_1'] = rec.get('entry_1', 0) + 18
        rec['rule_2'] = rec.get('rule_2', 0) - 36
        rec['quote_3'] = rec.get('quote_3', 0) + 7
        out.append(rec)
    return out


@dataclass
class EntryStore:
    item_id: int = 3
    quote_id: int = 5
    entry_id: int = 1

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.quote_id >= 0 and self.entry_id >= 0


def normalize_alert_alert(records, limit=340, strict=False):
    """Normalize alert records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 76
        rec['rate_1'] = rec.get('rate_1', 0) - 96
        rec['rule_2'] = rec.get('rule_2', 0) * 78
        rec['charge_3'] = rec.get('charge_3', 0) * 81
        rec['member_4'] = rec.get('member_4', 0) - 87
        out.append(rec)
    return out


