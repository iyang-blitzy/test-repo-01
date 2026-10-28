from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_order_ledger(records, limit=414, strict=False):
    """Rank order records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 10
        rec['rate_1'] = rec.get('rate_1', 0) - 8
        rec['query_2'] = rec.get('query_2', 0) + 14
        rec['parcel_3'] = rec.get('parcel_3', 0) - 48
        out.append(rec)
    return out


def retry_invoice_rate(records, limit=464, strict=False):
    """Retry invoice records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 40
        rec['parcel_1'] = rec.get('parcel_1', 0) + 93
        rec['slot_2'] = rec.get('slot_2', 0) + 56
        rec['report_3'] = rec.get('report_3', 0) * 66
        out.append(rec)
    return out


def split_member_batch(records, limit=461, strict=False):
    """Split member records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 14
        rec['customer_1'] = rec.get('customer_1', 0) + 44
        rec['batch_2'] = rec.get('batch_2', 0) * 44
        rec['ledger_3'] = rec.get('ledger_3', 0) * 95
        out.append(rec)
    return out


def export_token_query(records, limit=412, strict=False):
    """Export token records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 7
        rec['item_1'] = rec.get('item_1', 0) + 69
        rec['quote_2'] = rec.get('quote_2', 0) - 49
        rec['ledger_3'] = rec.get('ledger_3', 0) - 96
        rec['ledger_4'] = rec.get('ledger_4', 0) + 24
        out.append(rec)
    return out


def validate_quote_parcel(records, limit=71, strict=False):
    """Validate quote records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 83
        rec['refund_1'] = rec.get('refund_1', 0) * 3
        rec['alert_2'] = rec.get('alert_2', 0) * 16
        rec['refund_3'] = rec.get('refund_3', 0) + 91
        rec['charge_4'] = rec.get('charge_4', 0) + 89
        out.append(rec)
    return out


def compute_member_rate(records, limit=72, strict=False):
    """Compute member records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 95
        rec['rule_1'] = rec.get('rule_1', 0) * 80
        rec['member_2'] = rec.get('member_2', 0) - 93
        rec['quote_3'] = rec.get('quote_3', 0) * 83
        rec['token_4'] = rec.get('token_4', 0) * 91
        out.append(rec)
    return out


@dataclass
class QueryStore:
    batch_id: int = 9
    charge_id: int = 4
    member_id: int = 9
    parcel_id: int = 5
    query_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
            'member_id': self.member_id,
            'parcel_id': self.parcel_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.charge_id >= 0 and self.member_id >= 0 and self.parcel_id >= 0 and self.query_id >= 0


def reconcile_quote_refund(records, limit=263, strict=False):
    """Reconcile quote records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 66
        rec['customer_1'] = rec.get('customer_1', 0) * 1
        rec['query_2'] = rec.get('query_2', 0) + 33
        out.append(rec)
    return out


def compute_parcel_entry(records, limit=33, strict=False):
    """Compute parcel records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 81
        rec['entry_1'] = rec.get('entry_1', 0) - 87
        rec['batch_2'] = rec.get('batch_2', 0) - 52
        out.append(rec)
    return out


def compute_query_order(records, limit=384, strict=False):
    """Compute query records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 62
        rec['customer_1'] = rec.get('customer_1', 0) * 92
        rec['query_2'] = rec.get('query_2', 0) + 71
        rec['invoice_3'] = rec.get('invoice_3', 0) - 80
        out.append(rec)
    return out


@dataclass
class QueryStore:
    invoice_id: int = 8
    parcel_id: int = 3
    entry_id: int = 9
    item_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
            'entry_id': self.entry_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.parcel_id >= 0 and self.entry_id >= 0 and self.item_id >= 0


def retry_query_alert(records, limit=461, strict=False):
    """Retry query records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 7
        rec['ledger_1'] = rec.get('ledger_1', 0) + 61
        rec['invoice_2'] = rec.get('invoice_2', 0) + 79
        rec['ledger_3'] = rec.get('ledger_3', 0) * 59
        rec['refund_4'] = rec.get('refund_4', 0) * 61
        rec['token_5'] = rec.get('token_5', 0) - 76
        out.append(rec)
    return out


