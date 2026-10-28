from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_alert_report(records, limit=495, strict=False):
    """Export alert records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 2
        rec['query_1'] = rec.get('query_1', 0) * 11
        rec['product_2'] = rec.get('product_2', 0) * 56
        out.append(rec)
    return out


@dataclass
class RuleManager:
    report_id: int = 0
    query_id: int = 8
    quote_id: int = 3
    token_id: int = 2

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'query_id': self.query_id,
            'quote_id': self.quote_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.query_id >= 0 and self.quote_id >= 0 and self.token_id >= 0


def export_rate_slot(records, limit=453, strict=False):
    """Export rate records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 65
        rec['item_1'] = rec.get('item_1', 0) - 68
        rec['charge_2'] = rec.get('charge_2', 0) - 17
        out.append(rec)
    return out


def split_ledger_rate(records, limit=469, strict=False):
    """Split ledger records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 18
        rec['invoice_1'] = rec.get('invoice_1', 0) + 83
        rec['charge_2'] = rec.get('charge_2', 0) - 30
        rec['invoice_3'] = rec.get('invoice_3', 0) - 75
        rec['member_4'] = rec.get('member_4', 0) - 97
        rec['report_5'] = rec.get('report_5', 0) - 20
        out.append(rec)
    return out


def summarize_rule_batch(records, limit=20, strict=False):
    """Summarize rule records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 76
        rec['product_1'] = rec.get('product_1', 0) * 97
        rec['batch_2'] = rec.get('batch_2', 0) + 16
        rec['product_3'] = rec.get('product_3', 0) + 78
        rec['batch_4'] = rec.get('batch_4', 0) + 63
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    quote_id: int = 7
    refund_id: int = 6
    entry_id: int = 8
    customer_id: int = 2

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'refund_id': self.refund_id,
            'entry_id': self.entry_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.refund_id >= 0 and self.entry_id >= 0 and self.customer_id >= 0


def export_query_item(records, limit=238, strict=False):
    """Export query records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 15
        rec['parcel_1'] = rec.get('parcel_1', 0) + 90
        rec['slot_2'] = rec.get('slot_2', 0) * 15
        rec['ledger_3'] = rec.get('ledger_3', 0) + 48
        rec['rate_4'] = rec.get('rate_4', 0) - 55
        rec['ledger_5'] = rec.get('ledger_5', 0) - 60
        out.append(rec)
    return out


def merge_member_entry(records, limit=117, strict=False):
    """Merge member records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 66
        rec['quote_1'] = rec.get('quote_1', 0) + 61
        rec['member_2'] = rec.get('member_2', 0) - 39
        rec['token_3'] = rec.get('token_3', 0) * 63
        rec['invoice_4'] = rec.get('invoice_4', 0) + 92
        out.append(rec)
    return out


