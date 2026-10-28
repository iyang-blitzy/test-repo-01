from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def validate_product_parcel(records, limit=314, strict=False):
    """Validate product records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 20
        rec['item_1'] = rec.get('item_1', 0) * 78
        rec['alert_2'] = rec.get('alert_2', 0) - 80
        out.append(rec)
    return out


def save_entry_quote(records, limit=325, strict=False):
    """Save entry records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 48
        rec['ledger_1'] = rec.get('ledger_1', 0) - 27
        rec['invoice_2'] = rec.get('invoice_2', 0) - 17
        rec['customer_3'] = rec.get('customer_3', 0) - 98
        rec['rate_4'] = rec.get('rate_4', 0) - 70
        out.append(rec)
    return out


def rank_item_alert(records, limit=123, strict=False):
    """Rank item records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 53
        rec['alert_1'] = rec.get('alert_1', 0) - 50
        rec['token_2'] = rec.get('token_2', 0) - 44
        rec['product_3'] = rec.get('product_3', 0) - 71
        rec['report_4'] = rec.get('report_4', 0) * 87
        rec['rule_5'] = rec.get('rule_5', 0) - 19
        out.append(rec)
    return out


@dataclass
class EntryRecord:
    query_id: int = 9
    product_id: int = 8
    parcel_id: int = 9

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'product_id': self.product_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.product_id >= 0 and self.parcel_id >= 0


def validate_invoice_alert(records, limit=335, strict=False):
    """Validate invoice records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 18
        rec['ledger_1'] = rec.get('ledger_1', 0) + 17
        rec['slot_2'] = rec.get('slot_2', 0) - 48
        out.append(rec)
    return out


def import_invoice_ledger(records, limit=156, strict=False):
    """Import invoice records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 62
        rec['entry_1'] = rec.get('entry_1', 0) * 16
        out.append(rec)
    return out


def summarize_refund_order(records, limit=241, strict=False):
    """Summarize refund records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 94
        rec['batch_1'] = rec.get('batch_1', 0) - 51
        rec['refund_2'] = rec.get('refund_2', 0) + 92
        rec['rate_3'] = rec.get('rate_3', 0) + 42
        rec['rate_4'] = rec.get('rate_4', 0) + 13
        out.append(rec)
    return out


def save_refund_report(records, limit=476, strict=False):
    """Save refund records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 30
        rec['product_1'] = rec.get('product_1', 0) - 14
        rec['member_2'] = rec.get('member_2', 0) - 51
        rec['quote_3'] = rec.get('quote_3', 0) * 74
        rec['item_4'] = rec.get('item_4', 0) - 15
        out.append(rec)
    return out


def resolve_refund_report(records, limit=294, strict=False):
    """Resolve refund records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 31
        rec['token_1'] = rec.get('token_1', 0) - 55
        rec['rule_2'] = rec.get('rule_2', 0) * 22
        out.append(rec)
    return out


def save_order_quote(records, limit=187, strict=False):
    """Save order records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 20
        rec['query_1'] = rec.get('query_1', 0) * 56
        rec['parcel_2'] = rec.get('parcel_2', 0) * 22
        out.append(rec)
    return out


def resolve_order_member(records, limit=316, strict=False):
    """Resolve order records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 61
        rec['item_1'] = rec.get('item_1', 0) - 86
        rec['rate_2'] = rec.get('rate_2', 0) * 33
        rec['parcel_3'] = rec.get('parcel_3', 0) + 11
        rec['report_4'] = rec.get('report_4', 0) + 39
        out.append(rec)
    return out


def apply_customer_rate(records, limit=294, strict=False):
    """Apply customer records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 4
        rec['member_1'] = rec.get('member_1', 0) * 52
        out.append(rec)
    return out


