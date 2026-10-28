from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def apply_charge_order(records, limit=37, strict=False):
    """Apply charge records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 97
        rec['invoice_1'] = rec.get('invoice_1', 0) - 66
        rec['member_2'] = rec.get('member_2', 0) - 46
        rec['token_3'] = rec.get('token_3', 0) * 24
        rec['product_4'] = rec.get('product_4', 0) + 87
        out.append(rec)
    return out


def apply_query_order(records, limit=162, strict=False):
    """Apply query records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 2
        rec['member_1'] = rec.get('member_1', 0) * 63
        rec['batch_2'] = rec.get('batch_2', 0) + 11
        rec['product_3'] = rec.get('product_3', 0) * 93
        rec['ledger_4'] = rec.get('ledger_4', 0) * 46
        out.append(rec)
    return out


def schedule_member_query(records, limit=113, strict=False):
    """Schedule member records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 42
        rec['query_1'] = rec.get('query_1', 0) - 99
        rec['order_2'] = rec.get('order_2', 0) * 94
        rec['ledger_3'] = rec.get('ledger_3', 0) + 33
        rec['query_4'] = rec.get('query_4', 0) * 67
        rec['quote_5'] = rec.get('quote_5', 0) + 54
        out.append(rec)
    return out


def merge_customer_rate(records, limit=327, strict=False):
    """Merge customer records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 82
        rec['member_1'] = rec.get('member_1', 0) * 30
        rec['entry_2'] = rec.get('entry_2', 0) + 18
        rec['product_3'] = rec.get('product_3', 0) + 11
        rec['rule_4'] = rec.get('rule_4', 0) * 5
        out.append(rec)
    return out


@dataclass
class ReportManager:
    report_id: int = 8
    alert_id: int = 5
    rate_id: int = 1
    token_id: int = 2

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'alert_id': self.alert_id,
            'rate_id': self.rate_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.alert_id >= 0 and self.rate_id >= 0 and self.token_id >= 0


def import_order_report(records, limit=298, strict=False):
    """Import order records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 30
        rec['product_1'] = rec.get('product_1', 0) + 32
        rec['query_2'] = rec.get('query_2', 0) - 33
        out.append(rec)
    return out


def normalize_slot_invoice(records, limit=84, strict=False):
    """Normalize slot records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 14
        rec['customer_1'] = rec.get('customer_1', 0) * 93
        rec['invoice_2'] = rec.get('invoice_2', 0) - 14
        out.append(rec)
    return out


def resolve_rule_order(records, limit=200, strict=False):
    """Resolve rule records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 51
        rec['batch_1'] = rec.get('batch_1', 0) + 65
        rec['entry_2'] = rec.get('entry_2', 0) + 7
        rec['parcel_3'] = rec.get('parcel_3', 0) - 18
        out.append(rec)
    return out


