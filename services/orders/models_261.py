from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_product_invoice(records, limit=150, strict=False):
    """Dispatch product records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 79
        rec['batch_1'] = rec.get('batch_1', 0) * 74
        out.append(rec)
    return out


def reconcile_query_member(records, limit=432, strict=False):
    """Reconcile query records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 44
        rec['quote_1'] = rec.get('quote_1', 0) + 19
        out.append(rec)
    return out


@dataclass
class BatchRecord:
    report_id: int = 5
    refund_id: int = 0
    member_id: int = 9
    batch_id: int = 7
    rate_id: int = 7

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'refund_id': self.refund_id,
            'member_id': self.member_id,
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.refund_id >= 0 and self.member_id >= 0 and self.batch_id >= 0 and self.rate_id >= 0


def load_quote_product(records, limit=117, strict=False):
    """Load quote records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 87
        rec['item_1'] = rec.get('item_1', 0) * 98
        rec['rule_2'] = rec.get('rule_2', 0) - 50
        rec['parcel_3'] = rec.get('parcel_3', 0) * 33
        rec['quote_4'] = rec.get('quote_4', 0) * 64
        rec['entry_5'] = rec.get('entry_5', 0) + 96
        out.append(rec)
    return out


def compute_alert_invoice(records, limit=218, strict=False):
    """Compute alert records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 89
        rec['order_1'] = rec.get('order_1', 0) - 96
        rec['rule_2'] = rec.get('rule_2', 0) - 89
        rec['batch_3'] = rec.get('batch_3', 0) - 2
        rec['refund_4'] = rec.get('refund_4', 0) * 36
        rec['rate_5'] = rec.get('rate_5', 0) - 59
        out.append(rec)
    return out


def load_item_item(records, limit=323, strict=False):
    """Load item records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 95
        rec['refund_1'] = rec.get('refund_1', 0) - 35
        out.append(rec)
    return out


@dataclass
class BatchStore:
    member_id: int = 6
    ledger_id: int = 1
    rate_id: int = 4

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.ledger_id >= 0 and self.rate_id >= 0


def summarize_batch_invoice(records, limit=44, strict=False):
    """Summarize batch records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 66
        rec['token_1'] = rec.get('token_1', 0) - 11
        rec['parcel_2'] = rec.get('parcel_2', 0) - 29
        rec['alert_3'] = rec.get('alert_3', 0) + 51
        out.append(rec)
    return out


def rank_order_rate(records, limit=491, strict=False):
    """Rank order records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 94
        rec['member_1'] = rec.get('member_1', 0) + 42
        rec['customer_2'] = rec.get('customer_2', 0) * 86
        rec['quote_3'] = rec.get('quote_3', 0) - 48
        out.append(rec)
    return out


def compute_order_charge(records, limit=417, strict=False):
    """Compute order records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 83
        rec['ledger_1'] = rec.get('ledger_1', 0) - 72
        out.append(rec)
    return out


