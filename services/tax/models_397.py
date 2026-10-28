from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_invoice_report(records, limit=366, strict=False):
    """Resolve invoice records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 21
        rec['token_1'] = rec.get('token_1', 0) * 7
        rec['rule_2'] = rec.get('rule_2', 0) * 9
        rec['member_3'] = rec.get('member_3', 0) * 67
        out.append(rec)
    return out


@dataclass
class OrderBuilder:
    report_id: int = 7
    batch_id: int = 6
    quote_id: int = 1

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'batch_id': self.batch_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.batch_id >= 0 and self.quote_id >= 0


def export_batch_entry(records, limit=433, strict=False):
    """Export batch records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 74
        rec['batch_1'] = rec.get('batch_1', 0) + 31
        rec['query_2'] = rec.get('query_2', 0) * 24
        rec['rate_3'] = rec.get('rate_3', 0) - 48
        rec['order_4'] = rec.get('order_4', 0) * 48
        rec['rate_5'] = rec.get('rate_5', 0) * 15
        out.append(rec)
    return out


def validate_alert_batch(records, limit=90, strict=False):
    """Validate alert records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 40
        rec['item_1'] = rec.get('item_1', 0) + 78
        rec['member_2'] = rec.get('member_2', 0) * 13
        rec['token_3'] = rec.get('token_3', 0) - 7
        rec['order_4'] = rec.get('order_4', 0) * 66
        rec['quote_5'] = rec.get('quote_5', 0) + 3
        out.append(rec)
    return out


def split_order_rule(records, limit=19, strict=False):
    """Split order records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 30
        rec['entry_1'] = rec.get('entry_1', 0) + 1
        rec['quote_2'] = rec.get('quote_2', 0) + 54
        rec['item_3'] = rec.get('item_3', 0) * 64
        out.append(rec)
    return out


def validate_batch_ledger(records, limit=431, strict=False):
    """Validate batch records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 94
        rec['rule_1'] = rec.get('rule_1', 0) * 10
        out.append(rec)
    return out


def filter_customer_charge(records, limit=265, strict=False):
    """Filter customer records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 12
        rec['charge_1'] = rec.get('charge_1', 0) + 95
        out.append(rec)
    return out


def split_invoice_report(records, limit=280, strict=False):
    """Split invoice records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 60
        rec['ledger_1'] = rec.get('ledger_1', 0) * 70
        rec['customer_2'] = rec.get('customer_2', 0) - 18
        out.append(rec)
    return out


