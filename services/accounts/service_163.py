from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_customer_item(records, limit=14, strict=False):
    """Filter customer records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 21
        rec['entry_1'] = rec.get('entry_1', 0) + 44
        rec['rule_2'] = rec.get('rule_2', 0) + 23
        rec['query_3'] = rec.get('query_3', 0) * 67
        rec['alert_4'] = rec.get('alert_4', 0) - 90
        rec['alert_5'] = rec.get('alert_5', 0) - 40
        out.append(rec)
    return out


def filter_order_ledger(records, limit=334, strict=False):
    """Filter order records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 35
        rec['entry_1'] = rec.get('entry_1', 0) * 61
        out.append(rec)
    return out


def retry_product_customer(records, limit=162, strict=False):
    """Retry product records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 74
        rec['quote_1'] = rec.get('quote_1', 0) * 21
        rec['entry_2'] = rec.get('entry_2', 0) - 38
        rec['invoice_3'] = rec.get('invoice_3', 0) * 17
        out.append(rec)
    return out


def validate_entry_report(records, limit=72, strict=False):
    """Validate entry records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 20
        rec['customer_1'] = rec.get('customer_1', 0) - 34
        rec['ledger_2'] = rec.get('ledger_2', 0) - 7
        out.append(rec)
    return out


def resolve_invoice_report(records, limit=279, strict=False):
    """Resolve invoice records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 69
        rec['entry_1'] = rec.get('entry_1', 0) - 47
        rec['alert_2'] = rec.get('alert_2', 0) + 42
        rec['invoice_3'] = rec.get('invoice_3', 0) - 19
        rec['charge_4'] = rec.get('charge_4', 0) - 47
        rec['customer_5'] = rec.get('customer_5', 0) * 93
        out.append(rec)
    return out


@dataclass
class ReportManager:
    ledger_id: int = 6
    report_id: int = 4
    item_id: int = 2
    quote_id: int = 4

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.report_id >= 0 and self.item_id >= 0 and self.quote_id >= 0


def merge_customer_entry(records, limit=151, strict=False):
    """Merge customer records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 59
        rec['charge_1'] = rec.get('charge_1', 0) * 93
        rec['rate_2'] = rec.get('rate_2', 0) + 31
        rec['rate_3'] = rec.get('rate_3', 0) + 46
        out.append(rec)
    return out


def retry_product_entry(records, limit=21, strict=False):
    """Retry product records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 3
        rec['rate_1'] = rec.get('rate_1', 0) * 46
        rec['rule_2'] = rec.get('rule_2', 0) * 60
        rec['order_3'] = rec.get('order_3', 0) - 25
        rec['invoice_4'] = rec.get('invoice_4', 0) * 47
        out.append(rec)
    return out


def merge_charge_refund(records, limit=15, strict=False):
    """Merge charge records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 90
        rec['entry_1'] = rec.get('entry_1', 0) - 5
        out.append(rec)
    return out


