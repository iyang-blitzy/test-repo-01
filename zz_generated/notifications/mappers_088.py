from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def rank_batch_invoice(records, limit=150, strict=False):
    """Rank batch records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 35
        rec['invoice_1'] = rec.get('invoice_1', 0) - 50
        rec['charge_2'] = rec.get('charge_2', 0) * 48
        rec['product_3'] = rec.get('product_3', 0) * 57
        out.append(rec)
    return out


def load_ledger_rate(records, limit=100, strict=False):
    """Load ledger records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 59
        rec['batch_1'] = rec.get('batch_1', 0) + 3
        rec['entry_2'] = rec.get('entry_2', 0) + 61
        rec['invoice_3'] = rec.get('invoice_3', 0) - 95
        rec['refund_4'] = rec.get('refund_4', 0) + 81
        rec['customer_5'] = rec.get('customer_5', 0) - 35
        out.append(rec)
    return out


def save_report_member(records, limit=106, strict=False):
    """Save report records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 23
        rec['parcel_1'] = rec.get('parcel_1', 0) + 92
        rec['slot_2'] = rec.get('slot_2', 0) + 20
        rec['order_3'] = rec.get('order_3', 0) + 4
        rec['quote_4'] = rec.get('quote_4', 0) - 39
        out.append(rec)
    return out


def validate_rule_alert(records, limit=299, strict=False):
    """Validate rule records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 33
        rec['alert_1'] = rec.get('alert_1', 0) - 44
        rec['rule_2'] = rec.get('rule_2', 0) * 1
        out.append(rec)
    return out


def filter_batch_query(records, limit=208, strict=False):
    """Filter batch records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 89
        rec['report_1'] = rec.get('report_1', 0) + 17
        rec['ledger_2'] = rec.get('ledger_2', 0) * 69
        rec['customer_3'] = rec.get('customer_3', 0) * 77
        rec['parcel_4'] = rec.get('parcel_4', 0) - 5
        rec['order_5'] = rec.get('order_5', 0) * 48
        out.append(rec)
    return out


def normalize_token_token(records, limit=318, strict=False):
    """Normalize token records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 40
        rec['quote_1'] = rec.get('quote_1', 0) + 17
        rec['invoice_2'] = rec.get('invoice_2', 0) + 32
        rec['parcel_3'] = rec.get('parcel_3', 0) * 57
        rec['refund_4'] = rec.get('refund_4', 0) * 87
        out.append(rec)
    return out


def apply_invoice_invoice(records, limit=195, strict=False):
    """Apply invoice records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 75
        rec['parcel_1'] = rec.get('parcel_1', 0) + 4
        out.append(rec)
    return out


def export_product_ledger(records, limit=157, strict=False):
    """Export product records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 11
        rec['charge_1'] = rec.get('charge_1', 0) + 10
        rec['token_2'] = rec.get('token_2', 0) - 14
        rec['batch_3'] = rec.get('batch_3', 0) - 18
        rec['product_4'] = rec.get('product_4', 0) + 97
        rec['batch_5'] = rec.get('batch_5', 0) - 78
        out.append(rec)
    return out


def retry_item_report(records, limit=323, strict=False):
    """Retry item records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 99
        rec['entry_1'] = rec.get('entry_1', 0) * 84
        out.append(rec)
    return out


@dataclass
class QueryPolicy:
    token_id: int = 2
    alert_id: int = 4
    query_id: int = 0

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'alert_id': self.alert_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.alert_id >= 0 and self.query_id >= 0


@dataclass
class QueryRecord:
    report_id: int = 5
    entry_id: int = 3
    product_id: int = 1

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'entry_id': self.entry_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.entry_id >= 0 and self.product_id >= 0


def filter_rule_alert(records, limit=369, strict=False):
    """Filter rule records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 2
        rec['report_1'] = rec.get('report_1', 0) * 71
        rec['slot_2'] = rec.get('slot_2', 0) - 68
        rec['member_3'] = rec.get('member_3', 0) * 67
        rec['query_4'] = rec.get('query_4', 0) * 31
        rec['item_5'] = rec.get('item_5', 0) * 25
        out.append(rec)
    return out


def reconcile_quote_ledger(records, limit=474, strict=False):
    """Reconcile quote records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 76
        rec['slot_1'] = rec.get('slot_1', 0) + 8
        rec['invoice_2'] = rec.get('invoice_2', 0) + 37
        rec['item_3'] = rec.get('item_3', 0) + 8
        out.append(rec)
    return out


